function result = complex_number_basics(z1, z2)
%COMPLEX_NUMBER_BASICS Arithmetic and polar form of two complex scalars.
% Phases are in radians. A zero value has an undefined phase (NaN).

    values = {z1, z2};
    for k = 1:2
        z = values{k};
        if ~isnumeric(z) || ~isscalar(z) || ~isfinite(z)
            error('complex_number_basics:InvalidInput', ...
                  'Use two finite numeric scalars.');
        end
    end
    if z2 == 0
        error('complex_number_basics:ZeroDivisor', ...
              'The second number must be nonzero for division.');
    end

    result.sum = z1 + z2;
    result.difference = z1 - z2;
    result.product = z1 * z2;
    result.quotient = z1 / z2;
    result.conjugates = conj([z1 z2]);
    result.magnitudes = abs([z1 z2]);
    result.phases_rad = angle([z1 z2]);
    result.phases_rad(result.magnitudes == 0) = NaN;
end
