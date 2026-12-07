function wavelength_m = frequency_to_wavelength(frequency_hz)
%FREQUENCY_TO_WAVELENGTH Vacuum wavelength in metres, from frequency in Hz.
% Input may be a scalar or vector. Output keeps the same shape.
% Example: frequency_to_wavelength([100e6 300e6]) returns [3 1].

    if ~isnumeric(frequency_hz) || ~isreal(frequency_hz) || ...
            isempty(frequency_hz) || ~isvector(frequency_hz) || ...
            any(~isfinite(frequency_hz(:))) || any(frequency_hz(:) <= 0)
        error('frequency_to_wavelength:InvalidInput', ...
              'Frequencies must be positive finite values in Hz.');
    end
    c = 3e8; % Approximate speed of light in vacuum, m/s.
    wavelength_m = c ./ double(frequency_hz);
end
