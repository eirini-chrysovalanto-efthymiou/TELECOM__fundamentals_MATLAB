% Known values, unit conversions and invalid-input checks for Lab 1 topics.
z = complex_number_basics(4 + 6i, 2 - 5i);
assert(z.sum == 6 + 1i);
assert(z.difference == 2 + 11i);
assert(z.product == 38 - 8i);
assert(abs(z.quotient - (-22 + 32i) / 29) < 1e-12);
assert(isequal(z.conjugates, [4 - 6i, 2 + 5i]));
assert(abs(z.magnitudes(1) - sqrt(52)) < 1e-12);
assert(abs(z.magnitudes(1) * exp(1i*z.phases_rad(1)) - (4 + 6i)) < 1e-12);
zero = complex_number_basics(0, 1);
assert(isnan(zero.phases_rad(1)));

assert(norm(frequency_to_wavelength([100e6 300e6]) - [3 1]) < 1e-12);
assert(isequal(size(frequency_to_wavelength([100e6; 300e6])), [2 1]));
assert(abs(wavelength_to_frequency(10 / 100) - 3e9) < 1e-6);
frequencies = [1e6 900e6 2.4e9];
back = wavelength_to_frequency(frequency_to_wavelength(frequencies));
assert(max(abs(back - frequencies) ./ frequencies) < 1e-12);

budget = link_budget(1, 0, 0, 0, 30, 0);
assert(abs(budget.transmit_dbm - 30) < 1e-12);
assert(abs(budget.received_dbm) < 1e-12);
assert(abs(budget.received_mw - 1) < 1e-12);
with_gain = link_budget(1, 10, 0, 0, 30, 0);
with_loss = link_budget(1, 0, 0, 3, 30, 0);
assert(abs(with_gain.received_mw / budget.received_mw - 10) < 1e-12);
assert(abs(with_loss.received_mw / budget.received_mw - 10^(-3/10)) < 1e-12);

cases = {@() complex_number_basics(1, 0), ...
         @() complex_number_basics(NaN, 1), ...
         @() frequency_to_wavelength(0), ...
         @() frequency_to_wavelength([1 Inf]), ...
         @() frequency_to_wavelength('GHz'), ...
         @() wavelength_to_frequency(-1), ...
         @() wavelength_to_frequency(1i), ...
         @() link_budget(0, 0, 0, 0, 30, 0), ...
         @() link_budget(1, 0, 0, -1, 30, 0), ...
         @() link_budget(1, NaN, 0, 0, 30, 0)};
expected = {'complex_number_basics:ZeroDivisor', ...
            'complex_number_basics:InvalidInput', ...
            'frequency_to_wavelength:InvalidInput', ...
            'frequency_to_wavelength:InvalidInput', ...
            'frequency_to_wavelength:InvalidInput', ...
            'wavelength_to_frequency:InvalidInput', ...
            'wavelength_to_frequency:InvalidInput', ...
            'link_budget:InvalidInput', ...
            'link_budget:InvalidInput', ...
            'link_budget:InvalidInput'};
for k = 1:numel(cases)
    rejected = false;
    try
        cases{k}();
    catch err
        rejected = strcmp(err.identifier, expected{k});
    end
    assert(rejected);
end
demo = lab1_topics_demo();
assert(abs(demo.link.received_mw - 1) < 1e-12);
disp('Lab 1 complex-number, conversion and link-budget checks passed.');
