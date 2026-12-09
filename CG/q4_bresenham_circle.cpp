// Q4: Bresenham circle algorithm, d = 3 - 2r
#include <graphics.h>
#include <iostream>
using namespace std;

void plot(int x, int y, int color) {
    putpixel(320 + x, 240 - y, color);
}

void plot8(int xc, int yc, int x, int y, int color) {
    plot(xc + x, yc + y, color);
    plot(xc - x, yc + y, color);
    plot(xc + x, yc - y, color);
    plot(xc - x, yc - y, color);
    plot(xc + y, yc + x, color);
    plot(xc - y, yc + x, color);
    plot(xc + y, yc - x, color);
    plot(xc - y, yc - x, color);
}

int main() {
    int xc, yc, r;
    cout << "Enter center (xc yc): ";
    cin >> xc >> yc;
    cout << "Enter radius: ";
    cin >> r;

    initwindow(640, 480);

    int x = 0, y = r;
    int d = 3 - 2 * r;

    cout << "\nPoints of one octant:\n";
    cout << "d\tx\ty\t(x+xc, y+yc)\n";

    while (x <= y) {
        cout << d << "\t" << x << "\t" << y << "\t("
             << xc + x << ", " << yc + y << ")" << endl;
        plot8(xc, yc, x, y, YELLOW);   // full circle by symmetry

        if (d < 0) {
            d = d + 4 * x + 6;
        } else {
            d = d + 4 * (x - y) + 10;
            y--;
        }
        x++;
    }

    getch();
    closegraph();
    return 0;
}
