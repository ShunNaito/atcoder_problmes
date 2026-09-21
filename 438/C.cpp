// C.pyを変換したもの
#include <bits/stdc++.h>
using namespace std;

int main() {
    int N;
    cin >> N;

    vector<int> A(N);
    for (int i = 0; i < N; i++) {
        cin >> A[i];
    }

    vector<pair<int, int>> number_count;

    int i = 0;
    while (i < N) {
        int number = A[i];
        int j = i;

        while (j < N && A[j] == number) {
            j++;
        }

        number_count.push_back({number, j - i});
        i = j;
    }

    i = 0;
    while (i < (int)number_count.size()) {
        if (number_count[i].second >= 4) {
            number_count[i].second -= 4;

            if (i - 1 >= 0 &&
                number_count[i].second == 0 &&
                i + 1 < (int)number_count.size()) {

                int j = 1;
                while (i - j >= 0 && number_count[i - j].second == 0) {
                    j++;
                }

                int k = 1;
                while (i + k < (int)number_count.size() &&
                       number_count[i + k].second == 0) {
                    k++;
                }

                if (number_count[i - j].first == number_count[i + k].first) {
                    number_count[i - j].second += number_count[i + k].second;
                    number_count[i + k].second = 0;
                }

                i -= j;
            }
        } else {
            i++;
        }
    }

    int ans = 0;
    for (int i = 0; i < (int)number_count.size(); i++) {
        ans += number_count[i].second;
    }

    cout << ans << '\n';

    return 0;
}