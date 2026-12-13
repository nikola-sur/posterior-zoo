#!/usr/bin/env python3
"""Cauchy location — standalone Stan NUTS sampler.

Setup (Python, C++ compiler and make required):
    python -m pip install cmdstanpy==1.3.2
    python -c "import cmdstanpy; cmdstanpy.install_cmdstan()"
Run:
    python sample_stan.py --draws 1000 --warmup 1000 --seed 42 --output samples.csv

Contains the complete Stan model and fixed catalogue inputs. No repository checkout needed.
Samples are MCMC output, not certified independent/reference draws. Inspect the
saved CmdStan diagnostics and compare chains before scientific use; difficult
geometry and mode trapping are intentional features of these targets.
Source: https://jmlr.org/papers/v23/20-1426.html
A scalar location on the real line, flat Lebesgue prior, known Cauchy scale 1. For the exact paper-code realization call R set.seed(100), draw 50 observations from Cauchy(−10,1) and 50 from Cauchy(10,1), in that order. The paper describes random mixture membership. The code fixes the group sizes.
"""
import argparse
from pathlib import Path
import json
import numpy as np
from cmdstanpy import CmdStanModel

DATA = {'D': 1, 'model_id': 2, 'N': 100, 'dat': [-8.550531141672646, -8.950591755164098, -16.028730736674824, -9.820990981740474, 0.08795404562366826, 9.596329217580724, -10.668621252943979, -7.682736999481884, -16.787933111771885, -9.40748991341214, -12.414289139421339, -10.388079393700789, -8.7884680688723, -6.9713468045543685, -10.924092926416016, -11.702830349717546, -9.25108231874542, -7.9170879379600585, -7.8839559597621065, -11.468570260489956, -18.85103522302733, -11.282491496212053, -18.260211574666656, -11.006478630060665, -6.100097410500373, -9.402563447445514, -10.879935989552378, -10.388845663743977, -16.431828439737007, -8.808657075489045, 17.20767129361182, -10.228462800475318, -8.057167572582973, -10.145021837329846, -11.420254448183492, -10.361962631682688, -9.363584577637939, -12.32305059368479, -10.03279698347397, -9.56618347885903, -8.301055963116971, -10.45106147601008, -10.840135206077916, -10.602890576484084, -12.971717104032969, 26.293671331260526, -10.825376602654856, -10.380646164154296, -9.235760215138132, -8.55713730259792, 11.697349638164999, 10.720221184918024, 10.913925123447187, 11.17000572208197, 6.610546702637315, 11.021534304904156, 10.408656552807086, 10.881093259011624, 6.840628881829732, 10.782791572387977, 18.73110695088194, 7.992399063648425, 9.875499362665442, 8.384123319334972, 15.74551540434408, 12.087093786344969, 17.144012667926212, 15.774069413001902, 10.969631614327259, 8.570956546231564, 13.534552889781157, 11.663664876207678, 5.6896917265805635, 9.89595150703475, 8.204846011390764, 7.579286916311693, 9.516528307198842, 9.144717247264063, 9.425552120855523, 10.295679156687328, 17.82202190215401, 6.902400365147479, 9.742312193346637, 9.94598781583677, 10.119321805724015, 5.997770181355486, 8.889253001497504, 10.992129338440874, 11.38310063240586, 8.890322844562434, 9.699068186138108, 10.774757931963302, 12.093236682676544, 16.10252597563818, 9.697258499808957, 12.76232989824981, -8.212780880154465, 10.415093823855765, 10.094989816239703, 9.128412152809116], 'bounded': 0, 'lower_box': [0.0], 'upper_box': [1.0]}
STAN = 'functions {\n  real physical_kernel(vector x, int model_id, vector dat) {\n    int D = rows(x);\n    return -sum(log1p(square(dat - x[1])));\n  }\n}\ndata {\n  int<lower=1> D;\n  int<lower=2,upper=2> model_id;\n  int<lower=0> N;\n  vector[N] dat;\n  int<lower=0,upper=1> bounded;\n  vector[D] lower_box;\n  vector[D] upper_box;\n}\nparameters { vector[D] z; }\nmodel {\n  vector[D] x=z;\n  if (bounded) {\n    x=lower_box+(upper_box-lower_box) .* inv_logit(z);\n    target += sum(log(upper_box-lower_box)+log_inv_logit(z)+log1m_inv_logit(z));\n  }\n  target += physical_kernel(x,model_id,dat);\n}\n'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000, help='Post-warmup draws per chain')
    parser.add_argument('--warmup', type=int, default=1000)
    parser.add_argument('--chains', type=int, default=4)
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--output', type=Path, default=Path('samples.csv'))
    args = parser.parse_args()
    if min(args.draws, args.chains, args.warmup, args.seed) < 1:
        parser.error('draws, chains, warmup and seed must be positive')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    work = args.output.parent / (args.output.stem + '_stan')
    work.mkdir(exist_ok=True)
    stan_file = work / 'model.stan'
    if not stan_file.exists() or stan_file.read_text() != STAN:
        stan_file.write_text(STAN)
    (work / 'data.json').write_text(json.dumps(DATA))
    model = CmdStanModel(stan_file=str(stan_file))
    fit = model.sample(data=DATA, chains=args.chains, parallel_chains=1,
                       iter_sampling=args.draws, iter_warmup=args.warmup,
                       seed=args.seed, inits=None, adapt_delta=0.9,
                       output_dir=str(work), show_progress=False)
    if True:
        values = fit.stan_variable('z')
        if DATA.get('bounded'):
            values = np.asarray(DATA['lower_box']) + (np.asarray(DATA['upper_box'])-DATA['lower_box']) * (0.5 + 0.5*np.tanh(values/2))
        names = [f'x[{i+1}]' for i in range(DATA['D'])]
    # CmdStanPy concatenates chains, with each chain's iterations contiguous.
    chain = np.repeat(np.arange(1, args.chains+1), args.draws)
    draw = np.tile(np.arange(1, args.draws+1), args.chains)
    np.savetxt(args.output, np.column_stack((chain, draw, values)), delimiter=',',
               header=','.join(['chain','draw'] + names), comments='')
    diagnostics = fit.diagnose()
    (work / 'diagnostics.txt').write_text(diagnostics)
    print(diagnostics)
    print(f'Saved {len(values)} draws to {args.output}; diagnostics in {work}')

if __name__ == '__main__':
    main()
