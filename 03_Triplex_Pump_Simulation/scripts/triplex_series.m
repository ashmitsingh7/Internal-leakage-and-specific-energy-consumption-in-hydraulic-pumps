function [t, x, unitOut] = triplex_series(L, pathCell, unitWanted)
%TRIPLEX_SERIES Read one Simscape logged series, converted to unitWanted.
%   Errors if the conversion fails. It never returns native units silently.
%   Uses the simscape.logging.Series methods time() and values(unit).
s = L;
for k = 1:numel(pathCell)
    s = s.(pathCell{k});
end
ser = s.series;
t = ser.time();
t = t(:);
try
    x = ser.values(unitWanted);
catch ME
    error('triplex_series:unit', ...
        'Cannot convert %s to %s: %s', strjoin(pathCell, '.'), unitWanted, ME.message);
end
x = x(:);
unitOut = unitWanted;
end
