#include <bits/stdc++.h>
#include <graphics.h>
using namespace std;

int main()
{
    int xc, yc, r;

    cout << "Enter center (xc yc): ";
    cin >> xc >> yc;

    cout << "Enter radius: ";
    cin >> r;

    if (r <= 0)
    {
        cout << "Invalid radius!";
        return 0;
    }

    initwindow(800, 600, "Midpoint Circle");

    // Draw coordinate axes
    setcolor(WHITE);
    line(0, 300, 800, 300);
    line(400, 0, 400, 600);

    int x = 0, y = r;
    int p = 1 - r;
    int step = 0;

    setcolor(YELLOW);

    cout << "\nStep\tX\tY\tP\n";

    while (x <= y)
    {
        cout << step++ << "\t" << x << "\t"
             << y << "\t" << p << "\n";

        // Draw 8 symmetric points
        putpixel(400 + xc + x, 300 - yc - y, YELLOW);
        putpixel(400 + xc - x, 300 - yc - y, YELLOW);
        putpixel(400 + xc + x, 300 - yc + y, YELLOW);
        putpixel(400 + xc - x, 300 - yc + y, YELLOW);

        putpixel(400 + xc + y, 300 - yc - x, YELLOW);
        putpixel(400 + xc - y, 300 - yc - x, YELLOW);
        putpixel(400 + xc + y, 300 - yc + x, YELLOW);
        putpixel(400 + xc - y, 300 - yc + x, YELLOW);

        if (p < 0)
            p += 2 * x + 3;
        else
        {
            p += 2 * (x - y) + 5;
            y--;
        }

        x++;
    }

    getch();
    closegraph();

    return 0;
}
