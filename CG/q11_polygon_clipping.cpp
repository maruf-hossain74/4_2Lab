// Q11: Sutherland-Hodgman polygon clipping (left, right, bottom, top)
#include <graphics.h>
#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

struct Pt {
    float x, y;
};

float xmin, ymin, xmax, ymax;

// edge: 0 = left, 1 = right, 2 = bottom, 3 = top
bool isInside(Pt p, int edge) {
    if (edge == 0) return p.x >= xmin;
    if (edge == 1) return p.x <= xmax;
    if (edge == 2) return p.y >= ymin;
    return p.y <= ymax;
}

Pt intersect(Pt a, Pt b, int edge) {
    Pt p;
    if (edge == 0 || edge == 1) {
        p.x = (edge == 0) ? xmin : xmax;
        p.y = a.y + (b.y - a.y) * (p.x - a.x) / (b.x - a.x);
    } else {
        p.y = (edge == 2) ? ymin : ymax;
        p.x = a.x + (b.x - a.x) * (p.y - a.y) / (b.y - a.y);
    }
    return p;
}

vector<Pt> clipEdge(vector<Pt> in, int edge) {
    vector<Pt> out;
    int n = in.size();
    for (int i = 0; i < n; i++) {
        Pt a = in[i];
        Pt b = in[(i + 1) % n];
        bool aIn = isInside(a, edge);
        bool bIn = isInside(b, edge);

        if (aIn && bIn) {                 // in  -> in
            out.push_back(b);
        } else if (aIn && !bIn) {         // in  -> out
            out.push_back(intersect(a, b, edge));
        } else if (!aIn && bIn) {         // out -> in
            out.push_back(intersect(a, b, edge));
            out.push_back(b);
        }                                 // out -> out : nothing
    }
    return out;
}

void drawPoly(vector<Pt> p, int color) {
    setcolor(color);
    int n = p.size();
    for (int i = 0; i < n; i++) {
        Pt a = p[i], b = p[(i + 1) % n];
        line(320 + round(a.x), 240 - round(a.y),
             320 + round(b.x), 240 - round(b.y));
    }
}

int main() {
    cout << "Enter window (x_min y_min x_max y_max): ";
    cin >> xmin >> ymin >> xmax >> ymax;
    int n;
    cout << "Number of polygon vertices: ";
    cin >> n;
    vector<Pt> poly(n);
    cout << "Enter vertices in order (x y):\n";
    for (int i = 0; i < n; i++)
        cin >> poly[i].x >> poly[i].y;

    vector<Pt> result = poly;
    const char *names[4] = {"Left", "Right", "Bottom", "Top"};
    for (int e = 0; e < 4; e++) {
        result = clipEdge(result, e);
        cout << "\nAfter " << names[e] << " edge:\n";
        for (int i = 0; i < (int)result.size(); i++)
            cout << "(" << result[i].x << ", " << result[i].y << ")\n";
        if (result.empty())
            cout << "(no vertices left)\n";
    }

    initwindow(640, 480);
    setcolor(WHITE);
    rectangle(320 + xmin, 240 - ymax, 320 + xmax, 240 - ymin);
    drawPoly(poly, RED);
    outtextxy(10, 10, (char*)"Original polygon - press a key");
    getch();

    cleardevice();
    setcolor(WHITE);
    rectangle(320 + xmin, 240 - ymax, 320 + xmax, 240 - ymin);
    drawPoly(result, YELLOW);
    outtextxy(10, 10, (char*)"Clipped polygon");
    getch();

    closegraph();
    return 0;
}
