#include <bits/stdc++.h>
#include <graphics.h>
using namespace std;

int main()
{
    int x1, y1, x2, y2;

    cout << "Enter starting point: ";
    cin >> x1 >> y1;

    cout << "Enter ending point: ";
    cin >> x2 >> y2;

    int dx = abs(x2 - x1);
    int dy = abs(y2 - y1);

    int sx = (x1 < x2) ? 1 : -1;
    int sy = (y1 < y2) ? 1 : -1;

    initwindow(800, 600, "Bresenham Line");

    // Draw coordinate axes
    setcolor(WHITE);
    line(0, 300, 800, 300);
    line(400, 0, 400, 600);

    setcolor(YELLOW);

    cout << "\nStep\tX\tY\tP\n";

    int p, step = 0;

    if (dx >= dy)
    {
        p = 2 * dy - dx;

        while (true)
        {
            cout << step++ << "\t" << x1 << "\t"
                 << y1 << "\t" << p << "\n";

            putpixel(400 + x1, 300 - y1, YELLOW);

            if (x1 == x2)
                break;

            if (p < 0)
                p += 2 * dy;
            else
            {
                p += 2 * (dy - dx);
                y1 += sy;
            }

            x1 += sx;
        }
    }
    else
    {
        p = 2 * dx - dy;

        while (true)
        {
            cout << step++ << "\t" << x1 << "\t"
                 << y1 << "\t" << p << "\n";

            putpixel(400 + x1, 300 - y1, YELLOW);

            if (y1 == y2)
                break;

            if (p < 0)
                p += 2 * dx;
            else
            {
                p += 2 * (dx - dy);
                x1 += sx;
            }

            y1 += sy;
        }
    }

    getch();
    closegraph();

    return 0;
}
