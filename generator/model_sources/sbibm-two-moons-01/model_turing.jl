# sbibm packaged two-moons log-potential, not the simulator density with a radial Jacobian.
# Source: sbibm f0bc44039e6b7e095c18d4e9e64819d75be76587, observation 1.
# The origin has zero density; choose an in-support initialization.
using Turing, LinearAlgebra

@model function target_model()
    theta ~ product_distribution(fill(Uniform(-1,1),2))
    u=OBSERVATION[1]+abs(sum(theta))/sqrt(2)-OFFSET
    v=OBSERVATION[2]-(theta[2]-theta[1])/sqrt(2)
    @addlogprob! u>=0 ? logpdf(Normal(RADIUS_MEAN,RADIUS_SD),hypot(u,v)) : -Inf
end
