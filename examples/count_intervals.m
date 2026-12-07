function counts = count_intervals(values)
    % COUNT_INTERVALS Count (0.75,1], (0.25,0.75], [0,0.25], in that order.
    if ~isnumeric(values) || ~isreal(values) || any(~isfinite(values(:))) || ...
            any(values(:) < 0 | values(:) > 1)
        error('count_intervals:InvalidInput', 'Values must be finite real numbers in [0,1].');
    end
    values = values(:);
    counts = [sum(values > 0.75 & values <= 1), ...
              sum(values > 0.25 & values <= 0.75), ...
              sum(values >= 0 & values <= 0.25)];
end
