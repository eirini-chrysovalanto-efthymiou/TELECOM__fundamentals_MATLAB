function frequency_hz = wavelength_to_frequency(wavelength_m)
%WAVELENGTH_TO_FREQUENCY Vacuum frequency in Hz, from wavelength in metres.
% Convert centimetres to metres before calling: wavelength_cm / 100.

    if ~isnumeric(wavelength_m) || ~isreal(wavelength_m) || ...
            isempty(wavelength_m) || ~isvector(wavelength_m) || ...
            any(~isfinite(wavelength_m(:))) || any(wavelength_m(:) <= 0)
        error('wavelength_to_frequency:InvalidInput', ...
              'Wavelengths must be positive finite values in metres.');
    end
    c = 3e8; % Approximate speed of light in vacuum, m/s.
    frequency_hz = c ./ double(wavelength_m);
end
