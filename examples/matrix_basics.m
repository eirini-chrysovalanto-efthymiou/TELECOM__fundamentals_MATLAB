function result = matrix_basics()
    % MATRIX_BASICS Reviewed examples from the original matrix study notes.
    A = [1:5; -5:2:3; 100:-10:60; 9:-5:-11];
    B = [exp(1:5); log(5:-1:1); cos(pi:-pi/4:0)];
    triangular = eye(5);
    for i = 1:5
        for j = 1:5
            if i == j
                triangular(i, j) = 0;
            elseif i < j
                triangular(i, j) = 7;
            else
                triangular(i, j) = -7;
            end
        end
    end
    coefficients = [1 2 -1 3; 2 3 1 5; 1 1 4 1; -3 -1 2 -1];
    rhs = [8; 12; 9; 3];
    solution = coefficients \ rhs;
    old_rng = rng;
    restore_rng = onCleanup(@() rng(old_rng));
    rng(42, 'twister');
    values = rand(100, 1);
    result = struct('A', A, 'B', B, 'vertical', [A(1,:); B(2,:)], ...
        'horizontal', [A(1,:) B(2,:)], 'triangular', triangular, ...
        'coefficients', coefficients, 'rhs', rhs, 'solution', solution, ...
        'random_values', values, 'interval_counts', count_intervals(values));
end
