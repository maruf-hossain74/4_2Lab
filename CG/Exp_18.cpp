#include <bits/stdc++.h>
#include <graphics.h>
using namespace std;

const int W = 900, H = 700;

void drawCurve(double x0, double y0,
               double x1, double y1,
               double x2, double y2,
               double x3, double y3, int level) {

    if (level == 0) {
        double oldX = x0, oldY = y0;

        for (int i = 1; i <= 100; i++) {
            double t = i / 100.0;
            double u = 1 - t;

            double x = u*u*u*x0 + 3*u*u*t*x1
                     + 3*u*t*t*x2 + t*t*t*x3;

            double y = u*u*u*y0 + 3*u*u*t*y1
                     + 3*u*t*t*y2 + t*t*t*y3;

            setcolor(YELLOW);
            line(450 + oldX, 350 - oldY,
                 450 + x, 350 - y);

            // Show calculated points
            putpixel(450 + x, 350 - y, WHITE);

            oldX = x;
            oldY = y;
        }
        return;
    }

    // Calculate midpoints
    double ax = (x0+x1)/2, ay = (y0+y1)/2;
    double bx = (x1+x2)/2, by = (y1+y2)/2;
    double cx = (x2+x3)/2, cy = (y2+y3)/2;

    double dx = (ax+bx)/2, dy = (ay+by)/2;
    double ex = (bx+cx)/2, ey = (by+cy)/2;

    double mx = (dx+ex)/2, my = (dy+ey)/2;

    // Subdivide into two curves
    drawCurve(x0,y0, ax,ay, dx,dy, mx,my, level-1);
    drawCurve(mx,my, ex,ey, cx,cy, x3,y3, level-1);
}

int main() {
    double x[4], y[4];
    int level;

    cout << "Enter four control points (x y):\n";

    for (int i = 0; i < 4; i++)
        cin >> x[i] >> y[i];

    cout << "Enter subdivision level (1-6): ";
    cin >> level;

    if (level < 1 || level > 6) {
        cout << "Invalid subdivision level!";
        return 0;
    }

    initwindow(W, H, "Curve Subdivision Algorithm");

    // Draw axes
    setcolor(DARKGRAY);
    line(0,350,900,350);
    line(450,0,450,700);

    // Draw control polygon
    setcolor(LIGHTGRAY);

    for (int i = 0; i < 3; i++)
        line(450+x[i],350-y[i],
             450+x[i+1],350-y[i+1]);

    // Show control points
    setcolor(WHITE);

    for (int i = 0; i < 4; i++)
        fillellipse(450+x[i],350-y[i],4,4);

    // Apply subdivision
    drawCurve(x[0],y[0],x[1],y[1],
              x[2],y[2],x[3],y[3],level);

    cout << "Curve subdivision completed.";

    getch();
    closegraph();

    return 0;
}
