
#include <iostream>
#include <graphics.h>
#include <conio.h>
using namespace std;

int main() {
    int n;
    double x[10], y[10];
    double t, u, b0, b1, b2;
    double px, py, oldx, oldy;

    cout << "Enter number of control points (3-10): ";
    cin >> n;

    if (n < 3 || n > 10) {
        cout << "Enter between 3 and 10 points.";
        return 0;
    }

    cout << "Enter control points (x y):\n";

    for (int i = 0; i < n; i++) {
        cout << "P" << i << ": ";
        cin >> x[i] >> y[i];
    }

    initwindow(900, 700, "B-Spline Curve");

    // Draw X and Y axes
    setcolor(WHITE);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    // Draw control polygon
    setcolor(LIGHTGRAY);

    for (int i = 0; i < n-1; i++)
        line(450+x[i], 350-y[i],
             450+x[i+1], 350-y[i+1]);

    // Draw control points
    setcolor(WHITE);

    for (int i = 0; i < n; i++)
        circle(450+x[i], 350-y[i], 5);

    // Draw B-Spline curve
    setcolor(YELLOW);

    for (int i = 0; i < n-2; i++) {

        for (int j = 0; j <= 100; j++) {

            t = j / 100.0;
            u = 1 - t;

            // Basis functions
            b0 = u*u / 2;
            b1 = (1 + 2*t - 2*t*t) / 2;
            b2 = t*t / 2;

            // Calculate B-Spline point
            px = b0*x[i] + b1*x[i+1] + b2*x[i+2];
            py = b0*y[i] + b1*y[i+1] + b2*y[i+2];

            // Draw calculated point
            putpixel(450+px, 350-py, YELLOW);

            if (i == 0 && j == 0)
                oldx = 450+px, oldy = 350-py;

            else
                line(oldx, oldy, 450+px, 350-py);

            oldx = 450+px;
            oldy = 350-py;
        }
    }

    getch();
    closegraph();

    return 0;
}
