#include <bits/stdc++.h>
#include <graphics.h>
using namespace std;

int main() {
    int a, b;
    int x, y, oldx, oldy;
    float t;

    cout << "Enter semi-major axis (a): ";
    cin >> a;

    cout << "Enter semi-minor axis (b): ";
    cin >> b;

    initwindow(900, 700, "Ellipse Drawing");

    // Draw X and Y axes
    setcolor(WHITE);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    // Draw ellipse using formula
    setcolor(YELLOW);

    for (int angle = 0; angle <= 360; angle++) {
        t = angle * 3.14159 / 180;

        // Ellipse formula
        x = a * cos(t);
        y = b * sin(t);

        // Show calculated points
        putpixel(450+x, 350-y, YELLOW);

        // Connect consecutive points
        if (angle > 0)
            line(oldx, oldy, 450+x, 350-y);

        oldx = 450+x;
        oldy = 350-y;
    }

    getch();
    closegraph();

    return 0;
}
