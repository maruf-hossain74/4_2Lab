
#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>
#include <graphics.h>
#include <conio.h>
using namespace std;

const int W = 900, H = 700;

struct Point {
    double x, y;
};

struct Node {
    Point p;
    int pair;
    bool intersection, entry, visited;
};

int sx(double x) { return 450 + lround(x); }
int sy(double y) { return 350 - lround(y); }

double area(vector<Point> p) {
    double a = 0;
    for (int i = 0; i < p.size(); i++)
        a += p[i].x * p[(i+1)%p.size()].y
           - p[(i+1)%p.size()].x * p[i].y;
    return a / 2;
}

bool inside(Point p, double xmin, double ymin,
            double xmax, double ymax) {
    return p.x >= xmin && p.x <= xmax &&
           p.y >= ymin && p.y <= ymax;
}

int main() {
    int n;

    cout << "Enter number of polygon vertices: ";
    cin >> n;

    if (n < 3) {
        cout << "Invalid polygon!";
        return 0;
    }

    vector<Point> poly(n);

    cout << "Enter polygon vertices:\n";
    for (int i = 0; i < n; i++)
        cin >> poly[i].x >> poly[i].y;

    double xmin, ymin, xmax, ymax;

    cout << "Enter clipping window: ";
    cin >> xmin >> ymin >> xmax >> ymax;

    if (xmin >= xmax || ymin >= ymax) {
        cout << "Invalid clipping window!";
        return 0;
    }

    // Make polygon counterclockwise
    if (area(poly) < 0)
        reverse(poly.begin(), poly.end());

    Point rect[4] = {
        {xmin, ymin}, {xmax, ymin},
        {xmax, ymax}, {xmin, ymax}
    };

    vector<Node> subject, clip;
    vector<Point> intersections;

    vector<vector<pair<double, Node>>> sp(n), cp(4);

    int id = 0;

    // Find intersection points
    for (int i = 0; i < n; i++) {
        Point a = poly[i];
        Point b = poly[(i+1)%n];

        for (int j = 0; j < 4; j++) {
            Point c = rect[j];
            Point d = rect[(j+1)%4];

            double dx = b.x-a.x, dy = b.y-a.y;
            double ex = d.x-c.x, ey = d.y-c.y;

            double den = dx*ey - dy*ex;

            if (fabs(den) < 1e-8) continue;

            double t = ((c.x-a.x)*ey-(c.y-a.y)*ex)/den;
            double u = ((c.x-a.x)*dy-(c.y-a.y)*dx)/den;

            if (t > 0 && t < 1 && u > 0 && u < 1) {
                Point p = {a.x+t*dx, a.y+t*dy};

                Point next = {a.x+(t+0.00001)*dx,
                              a.y+(t+0.00001)*dy};

                bool entry = inside(next, xmin, ymin, xmax, ymax);

                Node s = {p, id, true, entry, false};
                Node cnode = {p, id, true, entry, false};

                sp[i].push_back({t, s});

                double pos = j + u;
                cp[j].push_back({pos, cnode});

                intersections.push_back(p);
                id++;
            }
        }
    }

    // Arrange subject polygon vertices and intersections
    for (int i = 0; i < n; i++) {
        subject.push_back({poly[i], -1, false, false, false});

        sort(sp[i].begin(), sp[i].end(),
             [](auto a, auto b) {
                 return a.first < b.first;
             });

        for (auto p : sp[i])
            subject.push_back(p.second);
    }

    // Arrange clipping rectangle vertices and intersections
    for (int i = 0; i < 4; i++) {
        clip.push_back({rect[i], -1, false, false, false});

        sort(cp[i].begin(), cp[i].end(),
             [](auto a, auto b) {
                 return a.first < b.first;
             });

        for (auto p : cp[i])
            clip.push_back(p.second);
    }

    vector<vector<Point>> results;

    // No intersections
    if (id == 0) {
        if (inside(poly[0], xmin, ymin, xmax, ymax))
            results.push_back(poly);
        else {
            bool in = false;

            for (int i = 0, j = n-1; i < n; j = i++) {
                if ((poly[i].y > ymin) != (poly[j].y > ymin) &&
                    xmin < (poly[j].x-poly[i].x) *
                    (ymin-poly[i].y)/(poly[j].y-poly[i].y)+poly[i].x)
                    in = !in;
            }

            if (in)
                results.push_back(vector<Point>(rect, rect+4));
        }
    }
    else {
        // Connect matching intersection points
        for (int i = 0; i < subject.size(); i++) {
            if (!subject[i].intersection) continue;

            for (int j = 0; j < clip.size(); j++) {
                if (clip[j].intersection &&
                    subject[i].pair == clip[j].pair) {
                    subject[i].pair = j;
                    clip[j].pair = i;
                    break;
                }
            }
        }

        // Trace clipped polygons
        for (int start = 0; start < subject.size(); start++) {
            if (!subject[start].intersection ||
                !subject[start].entry ||
                subject[start].visited)
                continue;

            vector<Point> result;
            int index = start;
            bool onSubject = true;

            for (int step = 0; step < 4*(subject.size()+clip.size()); step++) {
                vector<Node>& list = onSubject ? subject : clip;

                index = (index+1) % list.size();

                Node& node = list[index];
                result.push_back(node.p);

                if (node.intersection) {
                    if (onSubject && !node.entry) {
                        node.visited = true;
                        index = node.pair;
                        clip[index].visited = true;
                        onSubject = false;
                    }
                    else if (!onSubject && node.entry) {
                        node.visited = true;
                        index = node.pair;
                        subject[index].visited = true;
                        onSubject = true;

                        if (index == start) break;
                    }
                }
            }

            if (result.size() >= 3)
                results.push_back(result);
        }
    }

    // Display results
    cout << "\nNumber of clipped polygons: "
         << results.size() << endl;

    for (int i = 0; i < results.size(); i++) {
        cout << "\nPolygon " << i+1 << ":\n";

        for (Point p : results[i])
            cout << "(" << p.x << ", " << p.y << ")\n";
    }

    cout << "\nIntersection Points:\n";
    for (Point p : intersections)
        cout << "(" << p.x << ", " << p.y << ")\n";

    // Graphics window
    initwindow(W, H, "Weiler-Atherton Clipping");

    // Coordinate axes
    setcolor(DARKGRAY);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    // Clipping rectangle
    setcolor(WHITE);
    rectangle(sx(xmin), sy(ymax), sx(xmax), sy(ymin));

    // Original polygon
    setcolor(LIGHTGRAY);
    for (int i = 0; i < n; i++)
        line(sx(poly[i].x), sy(poly[i].y),
             sx(poly[(i+1)%n].x), sy(poly[(i+1)%n].y));

    // Clipped polygon
    setcolor(YELLOW);
    for (auto p : results) {
        for (int i = 0; i < p.size(); i++)
            line(sx(p[i].x), sy(p[i].y),
                 sx(p[(i+1)%p.size()].x),
                 sy(p[(i+1)%p.size()].y));
    }

    // Show calculated intersection points
    setcolor(RED);
    for (Point p : intersections)
        fillellipse(sx(p.x), sy(p.y), 5, 5);

    getch();
    closegraph();

    return 0;
}
