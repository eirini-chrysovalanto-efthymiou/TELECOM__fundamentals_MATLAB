function result = link_budget(transmit_w, tx_gain_db, rx_gain_db, ...
                              tx_loss_db, path_loss_db, rx_loss_db)
%LINK_BUDGET Received power from specified antenna gains and link losses.
% Power input: watts. Gains and losses: dB. Losses must be nonnegative.
% This exercise takes path loss as an input; it does not estimate it.

    inputs = {transmit_w, tx_gain_db, rx_gain_db, ...
              tx_loss_db, path_loss_db, rx_loss_db};
    for k = 1:numel(inputs)
        value = inputs{k};
        if ~isnumeric(value) || ~isreal(value) || ...
                ~isscalar(value) || ~isfinite(value)
            error('link_budget:InvalidInput', ...
                  'All inputs must be finite real numeric scalars.');
        end
    end
    if transmit_w <= 0 || any([tx_loss_db path_loss_db rx_loss_db] < 0)
        error('link_budget:InvalidInput', ...
              'Transmit power must be positive and losses nonnegative.');
    end

    result.transmit_dbm = 10 * log10(double(transmit_w)) + 30;
    result.total_gain_db = tx_gain_db + rx_gain_db;
    result.total_loss_db = tx_loss_db + path_loss_db + rx_loss_db;
    result.received_dbm = result.transmit_dbm + ...
                         result.total_gain_db - result.total_loss_db;
    result.received_mw = 10 ^ (result.received_dbm / 10);
end
