// Q2: Bresenham line drawing for all octants (integer arithmetic only)
#include <graphics.h>
#include <iostream>
#include <cstdlib>
using namespace std;

void plot(int x, int y, int color) {
    putpixel(320 + x, 240 - y, color);
}

int main() {
    int x1, y1, x2, y2;
    cout << "Enter first point (x1 y1): ";
    cin >> x1 >> y1;
    cout << "Enter second point (x2 y2): ";
    cin >> x2 >> y2;

    initwindow(640, 480);
    line(0, 240, 639, 240);
    line(320, 0, 320, 479);

    int dx = abs(x2 - x1);
    int dy = abs(y2 - y1);
    int sx = (x2 > x1) ? 1 : -1;   // direction of x
    int sy = (y2 > y1) ? 1 : -1;   // direction of y

    bool steep = false;
    if (dy > dx) {                 // slope > 1, swap dx and dy
        int t = dx;
        dx = dy;
        dy = t;
        steep = true;
    }

    int p = 2 * dy - dx;           // initial decision parameter
    int x = x1, y = y1;

    plot(x, y, YELLOW);
    cout << "\nStart point: (" << x << ", " << y << ")\n";
    cout << "\nStep\tp\tx\ty\n";

    for (int i = 1; i <= dx; i++) {
        int oldP = p;
        if (p >= 0) {              // move in both directions
            x += sx;
            y += sy;
            p += 2 * dy - 2 * dx;
        } else {                   // move in main direction only
            if (steep)
                y += sy;
            else
                x += sx;
            p += 2 * dy;
        }
        plot(x, y, YELLOW);
        cout << i << "\t" << oldP << "\t" << x << "\t" << y << endl;
    }

    getch();
    closegraph();
    return 0;
}
