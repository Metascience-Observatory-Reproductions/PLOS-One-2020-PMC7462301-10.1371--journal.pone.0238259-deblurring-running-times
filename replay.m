% Regenerate the running times (Time(s)) of Table 2 in PMC7462301 (PLoS ONE 2020, e0238259).
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same Mersenne Twister state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects); the
% first two draws are then 0.8147 and 0.9058, MATLAB's well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
moghaddam = 47.2  + 10*rand(17, 1);   % "Moghaddam [33]" Time(s), draws 0-16
radon     = 51.1  + 10*rand(17, 1);   % "Traditional Radon [25]" Time(s), draws 17-33
rbfnn     = 52.21 + 12*rand(17, 1);   % "RBFNN [5]" Time(s), draws 34-50
wang      = 10.84 +  3*rand(17, 1);   % "Wang [12]" Time(s), draws 51-67
rand(33, 1);                          % draws 68-100: not found in the paper
ours      = 10    +  2*rand(17, 1);   % "Our method" Time(s), draws 101-117
first = moghaddam(1:2);               % check: 55.3472 56.2579 (from 0.8147 and 0.9058)

% published Time(s) columns of Table 2, rows 1-17 (columns 4, 7, 10, 13, 16 of table2.csv)
fid = fopen('table2.csv'); fgetl(fid);
P = zeros(17, 5);
for i = 1:17
  c = strsplit(fgetl(fid), ',');
  P(i, :) = str2double(c([4 7 10 13 16]));
end
fclose(fid);

G = [moghaddam radon rbfnn wang ours];
printed = floor(100*G + 1e-9);                     % first two decimals (truncated) ...
printed(:, 3) = round(100*G(:, 3));                % ... except RBFNN, which is rounded
same = printed == round(100*P);
claimed = true(17, 5); claimed([1 16], 5) = false; % Our method rows 1 and 16: not reproduced

fprintf('first draws mapped: %.4f %.4f\n\n', first);
fprintf('%3s | %15s | %15s | %15s | %15s | %15s\n', 'row', 'Moghaddam', 'Trad. Radon', ...
        'RBFNN', 'Wang', 'Our method');
for i = 1:17
  fprintf('%3d |', i);
  for j = 1:5
    m = ' '; if ~claimed(i, j), m = '*'; end
    fprintf(' %6.2f / %6.2f%s|', P(i, j), printed(i, j)/100, m);
  end
  fprintf('\n');
end
fprintf('\n* not reproduced: Our method rows 1 and 16\n');
fprintf('%d of %d claimed Time(s) cells reproduced exactly as printed in MATLAB/Octave.\n', ...
        nnz(same & claimed), nnz(claimed));
