#include <bits/stdc++.h>
#include <graphics.h>
using namespace std;

const int W = 900, H = 700;

int main() {
    int n, x[20], y[20];

    cout << "Enter number of polygon vertices: ";
    cin >> n;

    if (n < 3 || n > 20) {
        cout << "Enter vertices between 3 and 20.";
        return 0;
    }

    cout << "Enter vertices (x y):\n";
    for (int i = 0; i < n; i++) {
        cin >> x[i] >> y[i];
    }

    initwindow(W, H, "Scan Line Polygon Filling");

    // Draw axes
    setcolor(DARKGRAY);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    // Find minimum and maximum Y
    int minY = 700, maxY = 0;

    for (int i = 0; i < n; i++) {
        int Y = 350 - y[i];

        if (Y < minY) minY = Y;
        if (Y > maxY) maxY = Y;

        // Show calculated vertices
        setcolor(WHITE);
        circle(450 + x[i], Y, 3);
    }

    // Scan Line Filling
    for (int py = minY; py < maxY; py++) {
        double inter[40];
        int count = 0;

        for (int i = 0; i < n; i++) {
            int j = (i + 1) % n;

            double x1 = 450 + x[i];
            double y1 = 350 - y[i];
            double x2 = 450 + x[j];
            double y2 = 350 - y[j];

            // Ignore horizontal edges
            if (y1 == y2) continue;

            // Calculate intersection point
            if (py >= min(y1, y2) && py < max(y1, y2)) {
                double X = x1 + (py - y1) * (x2 - x1) / (y2 - y1);

                inter[count++] = X;
            }
        }

        sort(inter, inter + count);

        // Fill between intersection pairs
        setcolor(LIGHTBLUE);

        for (int i = 0; i + 1 < count; i += 2) {
            int x1 = ceil(inter[i]);
            int x2 = floor(inter[i + 1]);

            for (int px = x1; px <= x2; px++)
                putpixel(px, py, LIGHTBLUE);
        }
    }

    // Draw polygon boundary
    setcolor(WHITE);

    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;

        line(450 + x[i], 350 - y[i],
             450 + x[j], 350 - y[j]);
    }

    cout << "\nScan Line filling completed.";

    getch();
    closegraph();

    return 0;
}
