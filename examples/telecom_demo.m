function result = telecom_demo(make_plots)
    % TELECOM_DEMO Reviewed versions of the original three signal exercises.
    if nargin < 1
        make_plots = true;
    end
    if ~islogical(make_plots) || ~isscalar(make_plots)
        error('telecom_demo:InvalidInput', 'make_plots must be true or false.');
    end
    old_rng = rng;
    restore_rng = onCleanup(@() rng(old_rng));
    rng(42, 'twister');
    noise_matrix = randn(10, 10);
    noise_vector = noise_matrix(:);
    fc = 900e6;
    carrier_time = (0:10) / (10 * fc);
    carrier = cos(2 * pi * fc * carrier_time);
    sigma = 0.2;
    carrier_noise = sigma * randn(size(carrier_time));
    noisy_carrier = carrier + carrier_noise;
    fs = 10e3;
    baseband_time = (0:1000) / fs;
    baseband = cos(2 * pi * 1e3 * baseband_time);
    result = struct('noise_matrix', noise_matrix, 'noise_vector', noise_vector, ...
        'carrier_time', carrier_time, 'carrier', carrier, ...
        'carrier_noise', carrier_noise, 'noisy_carrier', noisy_carrier, ...
        'noise_standard_deviation', sigma, 'baseband_time', baseband_time, ...
        'baseband', baseband, 'sampling_frequency', fs);
    if make_plots
        figure;
        plot(noise_vector);
        xlabel('Sample'); ylabel('Noise'); title('100 Gaussian noise samples'); grid on;
        figure;
        subplot(2, 1, 1);
        plot(carrier_time * 1e9, carrier);
        xlabel('Time (ns)'); ylabel('Amplitude'); title('900 MHz carrier'); grid on;
        subplot(2, 1, 2);
        plot(carrier_time * 1e9, noisy_carrier);
        xlabel('Time (ns)'); ylabel('Amplitude'); title('Carrier with Gaussian noise, sigma = 0.2'); grid on;
        figure;
        plot(baseband_time, baseband);
        xlabel('Time (s)'); ylabel('Amplitude'); title('1 kHz signal sampled at 10 kHz'); grid on;
    end
end
