#include <bits/stdc++.h>
#include <graphics.h>
using namespace std;

int main() {
    int x[4], y[4];
    int px, py, oldx, oldy;
    float t, u;

    cout << "Enter four control points (x y):\n";

    for (int i = 0; i < 4; i++) {
        cout << "P" << i << ": ";
        cin >> x[i] >> y[i];
    }

    initwindow(900, 700, "Bezier Curve");

    // Draw X and Y axes
    setcolor(WHITE);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    // Draw control polygon
    setcolor(LIGHTGRAY);

    for (int i = 0; i < 3; i++)
        line(450+x[i], 350-y[i],
             450+x[i+1], 350-y[i+1]);

    // Draw control points
    setcolor(WHITE);

    for (int i = 0; i < 4; i++)
        circle(450+x[i], 350-y[i], 5);

    // Calculate Bezier points
    setcolor(YELLOW);

    for (int i = 0; i <= 100; i++) {
        t = i / 100.0;
        u = 1 - t;

        // Bezier formula
        px = u*u*u*x[0] + 3*t*u*u*x[1]
           + 3*t*t*u*x[2] + t*t*t*x[3];

        py = u*u*u*y[0] + 3*t*u*u*y[1]
           + 3*t*t*u*y[2] + t*t*t*y[3];

        // Draw calculated point
        putpixel(450+px, 350-py, YELLOW);

        // Connect consecutive points
        if (i > 0)
            line(oldx, oldy, 450+px, 350-py);

        oldx = 450+px;
        oldy = 350-py;
    }

    getch();
    closegraph();

    return 0;
}
