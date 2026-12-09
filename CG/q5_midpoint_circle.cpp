// Q5: Midpoint circle algorithm, p = 1 - r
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
    int p = 1 - r;

    cout << "\np\tx\ty\n";

    while (x <= y) {
        cout << p << "\t" << x << "\t" << y << endl;
        plot8(xc, yc, x, y, YELLOW);

        x++;
        if (p < 0) {
            p = p + 2 * x + 1;
        } else {
            y--;
            p = p + 2 * (x - y) + 1;
        }
    }

    getch();
    closegraph();
    return 0;
}
