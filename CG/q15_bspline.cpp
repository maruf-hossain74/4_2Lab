// Q15: B-spline curve using Cox-de Boor recursion (uniform knot vector)
#include <graphics.h>
#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

// basis function N(i,k) at u, knot vector is 0, 1, 2, 3, ...
double N(int i, int k, double u) {
    if (k == 1)
        return (u >= i && u < i + 1) ? 1 : 0;

    double left = (u - i) / (k - 1) * N(i, k - 1, u);
    double right = (i + k - u) / (k - 1) * N(i + 1, k - 1, u);
    return left + right;
}

void drawSpline(vector<double> &px, vector<double> &py, int k, int color) {
    int n = px.size();
    double start = k - 1, end = n;       // valid range of u

    cout << "\nOrder " << k << ", knot vector: ";
    for (int i = 0; i < n + k; i++)
        cout << i << " ";
    cout << "\nu from " << start << " to " << end << endl;

    int oldx = 0, oldy = 0;
    for (int s = 0; s <= 300; s++) {
        double u = start + (end - start) * s / 300;
        if (s == 300) u = end - 0.000001;

        double x = 0, y = 0;
        for (int i = 0; i < n; i++) {
            double b = N(i, k, u);
            x += b * px[i];
            y += b * py[i];
        }
        int sx = 320 + round(x), sy = 240 - round(y);
        setcolor(color);
        if (s > 0)
            line(oldx, oldy, sx, sy);
        oldx = sx;
        oldy = sy;
    }
}

void drawControlPolygon(vector<double> &px, vector<double> &py) {
    int n = px.size();
    setcolor(DARKGRAY);
    for (int i = 0; i + 1 < n; i++)
        line(320 + px[i], 240 - py[i], 320 + px[i + 1], 240 - py[i + 1]);
    setcolor(WHITE);
    for (int i = 0; i < n; i++)
        circle(320 + px[i], 240 - py[i], 3);
}

int main() {
    int n;
    cout << "Number of control points (2 to 10): ";
    cin >> n;
    if (n < 2 || n > 10) {
        cout << "Invalid number\n";
        return 0;
    }
    vector<double> px(n), py(n);
    cout << "Enter control points (x y):\n";
    for (int i = 0; i < n; i++)
        cin >> px[i] >> py[i];

    initwindow(640, 480);

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. Draw B-spline of order k\n";
        cout << "2. Compare B-splines of two different orders\n";
        cout << "3. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        if (choice == 1) {
            int k;
            cout << "Order k (2 to " << n << "): ";
            cin >> k;
            if (k < 2 || k > n) {
                cout << "Invalid order\n";
                continue;
            }
            cleardevice();
            drawControlPolygon(px, py);
            outtextxy(10, 10, (char*)"B-spline curve (yellow)");
            drawSpline(px, py, k, YELLOW);
        }
        else if (choice == 2) {
            int k1, k2;
            cout << "First order (2 to " << n << "): ";
            cin >> k1;
            cout << "Second order (2 to " << n << "): ";
            cin >> k2;
            if (k1 < 2 || k1 > n || k2 < 2 || k2 > n) {
                cout << "Invalid order\n";
                continue;
            }
            cleardevice();
            drawControlPolygon(px, py);
            outtextxy(10, 10, (char*)"Yellow: first order, Green: second order");
            drawSpline(px, py, k1, YELLOW);
            drawSpline(px, py, k2, GREEN);
        }
        else if (choice != 3) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 3);

    closegraph();
    return 0;
}
