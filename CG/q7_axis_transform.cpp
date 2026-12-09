// Q7: Coordinate (axis) transformation of a point, verified with
//     the inverse object transformation
#include <iostream>
#include <cmath>
using namespace std;

// R = M * P
void applyMatrix(double M[3][3], double P[3], double R[3]) {
    for (int i = 0; i < 3; i++) {
        R[i] = 0;
        for (int k = 0; k < 3; k++)
            R[i] += M[i][k] * P[k];
    }
}

void verify(double x, double y, double R[3]) {
    cout << "Axis transformation formula : (" << x << ", " << y << ")\n";
    cout << "Inverse object transform    : (" << R[0] << ", " << R[1] << ")\n";
    if (fabs(x - R[0]) < 0.0001 && fabs(y - R[1]) < 0.0001)
        cout << "Verified: both are same\n";
    else
        cout << "Not matched\n";
}

int main() {
    double x, y;
    cout << "Enter point P (x y): ";
    cin >> x >> y;
    double P[3] = {x, y, 1};
    double R[3];

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. Translated axes\n";
        cout << "2. Rotated axes\n";
        cout << "3. Scaled axes\n";
        cout << "4. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        if (choice == 1) {
            double tx, ty;
            cout << "Enter translation of axes (tx ty): ";
            cin >> tx >> ty;
            // axes translated -> object translated by (-tx, -ty)
            double T[3][3] = {{1, 0, -tx}, {0, 1, -ty}, {0, 0, 1}};
            applyMatrix(T, P, R);
            cout << "\n(a) Translated axes\n";
            verify(x - tx, y - ty, R);
        }
        else if (choice == 2) {
            double angle;
            cout << "Enter rotation of axes in degrees: ";
            cin >> angle;
            double t = angle * 3.14159265358979 / 180;
            // axes rotated by t -> object rotated by -t
            double Ro[3][3] = {{cos(-t), -sin(-t), 0}, {sin(-t), cos(-t), 0}, {0, 0, 1}};
            applyMatrix(Ro, P, R);
            cout << "\n(b) Rotated axes\n";
            verify(x * cos(t) + y * sin(t), -x * sin(t) + y * cos(t), R);
        }
        else if (choice == 3) {
            double sx, sy;
            cout << "Enter scaling of axes (sx sy), not zero: ";
            cin >> sx >> sy;
            if (sx == 0 || sy == 0) {
                cout << "Scaling factor cannot be zero\n";
                continue;
            }
            // axes scaled by (sx, sy) -> object scaled by (1/sx, 1/sy)
            double S[3][3] = {{1 / sx, 0, 0}, {0, 1 / sy, 0}, {0, 0, 1}};
            applyMatrix(S, P, R);
            cout << "\n(c) Scaled axes\n";
            verify(x / sx, y / sy, R);
        }
        else if (choice != 4) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 4);

    return 0;
}
