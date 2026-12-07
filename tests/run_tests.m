root = fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root, 'examples'));
before = rng;
r = telecom_demo(false);
assert(isequal(before, rng));
assert(isequal(size(r.noise_matrix), [10 10]));
assert(isequal(r.noise_vector, r.noise_matrix(:)));
assert(numel(r.carrier_time) == 11);
assert(abs(r.carrier_time(end) - 1 / 900e6) < 1e-20);
assert(max(abs(r.noisy_carrier - r.carrier - r.carrier_noise)) < 1e-12);
assert(r.noise_standard_deviation == 0.2);
assert(numel(r.baseband_time) == 1001);
assert(abs(r.baseband_time(end) - 0.1) < 1e-12);
assert(abs(r.baseband(1) - 1) < 1e-12);
assert(abs(r.baseband(2) - cos(2*pi/10)) < 1e-12);
r2 = telecom_demo(false);
assert(isequal(r.noise_vector, r2.noise_vector));
assert(isequal(count_intervals([0 0.25 0.5 0.75 1]), [1 2 2]));
assert(isequal(count_intervals([]), [0 0 0]));
m = matrix_basics();
assert(isequal(size(m.vertical), [2 5]));
assert(isequal(size(m.horizontal), [1 10]));
assert(all(diag(m.triangular) == 0));
assert(m.triangular(1, 5) == 7 && m.triangular(5, 1) == -7);
assert(norm(m.coefficients * m.solution - m.rhs) < 1e-10);
assert(sum(m.interval_counts) == 100);
assert(isequal(before, rng));
invalid = {NaN, Inf, -0.1, 1.1, 1i, 'text'};
for k = 1:numel(invalid)
    rejected = false;
    try
        count_intervals(invalid{k});
    catch err
        rejected = strcmp(err.identifier, 'count_intervals:InvalidInput');
    end
    assert(rejected);
end
disp('Telecommunications and matrix checks passed.');
run(fullfile(root, 'tests', 'test_lab1_topics.m'));
