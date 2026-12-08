
#include <iostream>
#include <vector>
#include <graphics.h>
#include <conio.h>
using namespace std;

struct Point {
    double x, y;
};

int main() {
    int n;
    double xmin, ymin, xmax, ymax;

    cout << "Enter number of polygon points: ";
    cin >> n;

    vector<Point> poly(n);

    cout << "Enter polygon points (x y):\n";
    for (int i = 0; i < n; i++)
        cin >> poly[i].x >> poly[i].y;

    cout << "Enter clipping window (xmin ymin xmax ymax): ";
    cin >> xmin >> ymin >> xmax >> ymax;

    vector<Point> original = poly;
    vector<Point> intersections;

    // Clip against four boundaries
    for (int edge = 0; edge < 4; edge++) {
        vector<Point> result;

        for (int i = 0; i < poly.size(); i++) {
            Point a = poly[i];
            Point b = poly[(i + 1) % poly.size()];

            bool inA, inB;
            double x, y, v;

            // Check inside condition
            if (edge == 0) {          // Left
                v = xmin;
                inA = a.x >= v;
                inB = b.x >= v;
            }
            else if (edge == 1) {     // Right
                v = xmax;
                inA = a.x <= v;
                inB = b.x <= v;
            }
            else if (edge == 2) {     // Bottom
                v = ymin;
                inA = a.y >= v;
                inB = b.y >= v;
            }
            else {                    // Top
                v = ymax;
                inA = a.y <= v;
                inB = b.y <= v;
            }

            // Find intersection when inside status changes
            if (inA != inB) {
                if (edge < 2) {
                    x = v;
                    y = a.y + (b.y - a.y) * (v - a.x) / (b.x - a.x);
                }
                else {
                    y = v;
                    x = a.x + (b.x - a.x) * (v - a.y) / (b.y - a.y);
                }

                result.push_back({x, y});
                intersections.push_back({x, y});
            }

            // Add current point if it is inside
            if (inB)
                result.push_back(b);
        }

        poly = result;
    }

    cout << "\nClipped Polygon Points:\n";
    for (Point p : poly)
        cout << "(" << p.x << ", " << p.y << ")\n";

    cout << "\nIntersection Points:\n";
    for (Point p : intersections)
        cout << "(" << p.x << ", " << p.y << ")\n";

    // Draw graphics
    initwindow(900, 700, "Sutherland-Hodgman Clipping");

    // Draw original polygon
    setcolor(LIGHTGRAY);
    for (int i = 0; i < original.size(); i++) {
        int x1 = 450 + original[i].x;
        int y1 = 350 - original[i].y;
        int x2 = 450 + original[(i + 1) % original.size()].x;
        int y2 = 350 - original[(i + 1) % original.size()].y;
        line(x1, y1, x2, y2);
    }

    // Draw clipping rectangle
    setcolor(WHITE);
    rectangle(450 + xmin, 350 - ymax,
              450 + xmax, 350 - ymin);

    // Draw clipped polygon
    if (poly.size() >= 3) {
        setcolor(YELLOW);
        for (int i = 0; i < poly.size(); i++) {
            int x1 = 450 + poly[i].x;
            int y1 = 350 - poly[i].y;
            int x2 = 450 + poly[(i + 1) % poly.size()].x;
            int y2 = 350 - poly[(i + 1) % poly.size()].y;
            line(x1, y1, x2, y2);
        }
    }

    // Show intersection points in red
    setcolor(RED);
    setfillstyle(SOLID_FILL, RED);

    for (Point p : intersections)
        fillellipse(450 + p.x, 350 - p.y, 4, 4);

    getch();
    closegraph();

    return 0;
}
