function result = lab1_topics_demo()
%LAB1_TOPICS_DEMO Small practice examples from introductory lab topics.
% Run after addpath('examples'). No input prompts or extra packages needed.

    result.complex = complex_number_basics(4 + 6i, 2 - 5i);
    fprintf('Complex sum: %.2f %+.2fi\n', ...
            real(result.complex.sum), imag(result.complex.sum));
    fprintf('Magnitudes: %.4f, %.4f\n', result.complex.magnitudes);

    frequency_ghz = [0.1 0.3 0.9 2.4];
    result.wavelength_m = frequency_to_wavelength(frequency_ghz * 1e9);
    fprintf('\nFrequency (GHz)   Wavelength (m)\n');
    for k = 1:numel(frequency_ghz)
        fprintf('%10.2f        %10.4f\n', ...
                frequency_ghz(k), result.wavelength_m(k));
    end

    wavelength_cm = [10 30 100];
    result.frequency_hz = wavelength_to_frequency(wavelength_cm / 100);
    fprintf('\n10 cm corresponds to %.2f GHz\n', ...
            result.frequency_hz(1) / 1e9);

    % 1 W transmitter, no antenna gains, 30 dB path loss, no cable loss.
    result.link = link_budget(1, 0, 0, 0, 30, 0);
    fprintf('Received power: %.2f dBm = %.2f mW\n', ...
            result.link.received_dbm, result.link.received_mw);
end
