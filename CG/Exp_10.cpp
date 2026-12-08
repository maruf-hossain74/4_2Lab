
#include <iostream>
#include <graphics.h>
#include <conio.h>
using namespace std;

int main() {
    double x1, y1, x2, y2;
    double xmin, ymin, xmax, ymax;

    cout << "Enter line points: ";
    cin >> x1 >> y1 >> x2 >> y2;

    cout << "Enter clipping window: ";
    cin >> xmin >> ymin >> xmax >> ymax;

    if (xmin >= xmax || ymin >= ymax) {
        cout << "Invalid clipping window!";
        return 0;
    }

    double ox1 = x1, oy1 = y1;
    double ox2 = x2, oy2 = y2;

    double dx = x2 - x1;
    double dy = y2 - y1;

    double p[4] = {-dx, dx, -dy, dy};
    double q[4] = {x1-xmin, xmax-x1, y1-ymin, ymax-y1};

    double t1 = 0, t2 = 1;
    bool visible = true;

    for (int i = 0; i < 4; i++) {
        if (p[i] == 0) {
            if (q[i] < 0)
                visible = false;
        }
        else {
            double t = q[i] / p[i];

            if (p[i] < 0 && t > t1) t1 = t;
            if (p[i] > 0 && t < t2) t2 = t;
        }
    }

    if (t1 > t2) visible = false;

    if (visible) {
        x1 = ox1 + t1 * dx;
        y1 = oy1 + t1 * dy;
        x2 = ox1 + t2 * dx;
        y2 = oy1 + t2 * dy;

        cout << "\nIntersection Points:\n";
        cout << "(" << x1 << ", " << y1 << ")\n";
        cout << "(" << x2 << ", " << y2 << ")\n";
    }
    else {
        cout << "\nLine is outside!";
    }

    initwindow(900, 700, "Liang-Barsky Clipping");

    // Draw axes
    setcolor(DARKGRAY);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    // Draw clipping window
    setcolor(WHITE);
    rectangle(450 + xmin, 350 - ymax,
              450 + xmax, 350 - ymin);

    // Draw original line
    setcolor(LIGHTGRAY);
    line(450 + ox1, 350 - oy1,
         450 + ox2, 350 - oy2);

    // Draw clipped line and points
    if (visible) {
        setcolor(YELLOW);
        line(450 + x1, 350 - y1,
             450 + x2, 350 - y2);

        setcolor(RED);
        fillellipse(450 + x1, 350 - y1, 5, 5);
        fillellipse(450 + x2, 350 - y2, 5, 5);
    }

    getch();
    closegraph();

    return 0;
}
