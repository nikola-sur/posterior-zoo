# LJ38 canonical ensemble: doi:10.1063/1.481671, Eqs. 1--4.
# Load data_turing.jl first. Last atom at origin removes translation with constant
# Jacobian; rotation and labels remain. Supply distinct, confined initial positions.
# The hard wall can impede local HMC. z stores x,y,z of atom 1, then atom 2, etc.
using Turing, LinearAlgebra

@model function target_model()
    z ~ MvNormal(zeros(3*(N-1)), I)
    r = hcat(reshape(z,3,N-1), zeros(3))
    center = sum(r,dims=2)/N
    confined = all(sum((r .- center).^2,dims=1) .<= RADIUS^2)
    energy = zero(eltype(z))
    valid = confined
    for i in 1:N-1, j in i+1:N
        d2 = sum(abs2, r[:,i]-r[:,j])
        if d2 == 0
            valid = false
        else
            inv6 = d2^(-3)
            energy += 4*(inv6^2-inv6)
        end
    end
    # Cancel the Gaussian reference to get flat Cartesian volume measure.
    @addlogprob! valid ? -energy/TEMPERATURE + dot(z,z)/2 : -Inf
end
