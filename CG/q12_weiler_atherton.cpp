// Q12: Weiler-Atherton polygon clipping against a rectangular window
#include <graphics.h>
#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

struct Node {
    float x, y;
    int id;          // -1 for a normal vertex, else intersection number
    bool entering;   // used only for intersections
    float order;     // position used for sorting
};

float xmin, ymin, xmax, ymax;

Node makeNode(float x, float y, int id, bool entering, float order) {
    Node n;
    n.x = x;
    n.y = y;
    n.id = id;
    n.entering = entering;
    n.order = order;
    return n;
}

void sortByOrder(vector<Node> &v) {
    for (int i = 0; i < (int)v.size(); i++)
        for (int j = i + 1; j < (int)v.size(); j++)
            if (v[j].order < v[i].order) {
                Node t = v[i];
                v[i] = v[j];
                v[j] = t;
            }
}

// distance along window boundary, counter-clockwise from bottom-left
float boundaryPos(float x, float y, int side) {
    float w = xmax - xmin, h = ymax - ymin;
    if (side == 0) return x - xmin;                    // bottom
    if (side == 1) return w + (y - ymin);              // right
    if (side == 2) return w + h + (xmax - x);          // top
    return 2 * w + h + (ymax - y);                     // left
}

int findId(vector<Node> &v, int id) {
    for (int i = 0; i < (int)v.size(); i++)
        if (v[i].id == id)
            return i;
    return 0;
}

// remove points that are repeated (happens when an edge passes a corner)
vector<Node> removeRepeated(vector<Node> p) {
    vector<Node> r;
    for (int i = 0; i < (int)p.size(); i++) {
        Node next = p[(i + 1) % p.size()];
        if (fabs(p[i].x - next.x) > 0.01 || fabs(p[i].y - next.y) > 0.01)
            r.push_back(p[i]);
    }
    return r;
}

bool pointInPoly(float px, float py, vector<Node> &p) {
    bool inside = false;
    int n = p.size();
    for (int i = 0, j = n - 1; i < n; j = i++)
        if ((p[i].y > py) != (p[j].y > py) &&
            px < (p[j].x - p[i].x) * (py - p[i].y) / (p[j].y - p[i].y) + p[i].x)
            inside = !inside;
    return inside;
}

void drawPoly(vector<Node> &p, int color) {
    setcolor(color);
    int n = p.size();
    for (int i = 0; i < n; i++) {
        Node a = p[i], b = p[(i + 1) % n];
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
    vector<Node> poly;
    cout << "Enter vertices in order (x y):\n";
    for (int i = 0; i < n; i++) {
        float x, y;
        cin >> x >> y;
        poly.push_back(makeNode(x, y, -1, false, 0));
    }

    float wx1 = xmin, wy1 = ymin, wx2 = xmax, wy2 = ymax;   // for drawing

    // shrink window very slightly, so no vertex lies exactly on its border
    xmin += 0.0011;
    ymin += 0.0013;
    xmax -= 0.0017;
    ymax -= 0.0019;

    // make the polygon counter-clockwise
    float area = 0;
    for (int i = 0; i < n; i++)
        area += poly[i].x * poly[(i + 1) % n].y - poly[(i + 1) % n].x * poly[i].y;
    if (area < 0)
        for (int i = 0; i < n / 2; i++) {
            Node t = poly[i];
            poly[i] = poly[n - 1 - i];
            poly[n - 1 - i] = t;
        }

    // build the two lists: subject polygon and clip window
    vector<Node> subject, window;
    int count = 0;
    for (int i = 0; i < n; i++) {
        Node a = poly[i], b = poly[(i + 1) % n];
        subject.push_back(a);

        vector<Node> found;
        for (int side = 0; side < 4; side++) {
            float t, x, y;
            bool entering;
            if (side == 0 || side == 2) {            // bottom / top
                float Y = (side == 0) ? ymin : ymax;
                if ((a.y - Y) * (b.y - Y) >= 0) continue;
                t = (Y - a.y) / (b.y - a.y);
                x = a.x + t * (b.x - a.x);
                y = Y;
                if (x < xmin || x > xmax) continue;
                entering = (side == 0) ? (b.y > a.y) : (b.y < a.y);
            } else {                                 // right / left
                float X = (side == 1) ? xmax : xmin;
                if ((a.x - X) * (b.x - X) >= 0) continue;
                t = (X - a.x) / (b.x - a.x);
                x = X;
                y = a.y + t * (b.y - a.y);
                if (y < ymin || y > ymax) continue;
                entering = (side == 3) ? (b.x > a.x) : (b.x < a.x);
            }
            found.push_back(makeNode(x, y, count, entering, t));
            window.push_back(makeNode(x, y, count, entering,
                                      boundaryPos(x, y, side)));
            count++;
        }
        sortByOrder(found);
        for (int k = 0; k < (int)found.size(); k++)
            subject.push_back(found[k]);
    }

    // add the window corners
    window.push_back(makeNode(xmin, ymin, -1, false, boundaryPos(xmin, ymin, 0)));
    window.push_back(makeNode(xmax, ymin, -1, false, boundaryPos(xmax, ymin, 1)));
    window.push_back(makeNode(xmax, ymax, -1, false, boundaryPos(xmax, ymax, 2)));
    window.push_back(makeNode(xmin, ymax, -1, false, boundaryPos(xmin, ymax, 3)));
    sortByOrder(window);

    cout << "\nIntersection points:\n";
    for (int i = 0; i < (int)subject.size(); i++)
        if (subject[i].id >= 0)
            cout << "(" << round(subject[i].x * 100) / 100 << ", "
                 << round(subject[i].y * 100) / 100 << ") "
                 << (subject[i].entering ? "ENTERING" : "LEAVING") << endl;

    vector< vector<Node> > result;
    if (count == 0) {
        if (poly[0].x > xmin && poly[0].x < xmax &&
            poly[0].y > ymin && poly[0].y < ymax)
            result.push_back(poly);          // polygon fully inside window
        else if (pointInPoly(xmin, ymin, poly))
            result.push_back(window);        // window fully inside polygon
    }

    vector<bool> visited(count, false);
    for (int s = 0; s < (int)subject.size(); s++) {
        int start = subject[s].id;
        if (start < 0 || !subject[s].entering || visited[start])
            continue;

        visited[start] = true;
        vector<Node> piece;
        bool onSubject = true;
        int i = s;
        do {
            vector<Node> &list = onSubject ? subject : window;
            piece.push_back(list[i]);
            i = (i + 1) % list.size();
            Node next = list[i];

            if (next.id >= 0 && onSubject && !next.entering) {
                onSubject = false;               // leaving: follow window
                i = findId(window, next.id);
            } else if (next.id >= 0 && !onSubject && next.entering) {
                onSubject = true;                // entering: follow polygon
                visited[next.id] = true;
                i = findId(subject, next.id);
            }
        } while ((onSubject ? subject : window)[i].id != start &&
                 piece.size() < subject.size() + window.size());

        result.push_back(removeRepeated(piece));
    }

    cout << "\nNumber of clipped polygons: " << result.size() << endl;
    for (int k = 0; k < (int)result.size(); k++) {
        cout << "Polygon " << k + 1 << ":\n";
        for (int i = 0; i < (int)result[k].size(); i++)
            cout << "  (" << round(result[k][i].x * 100) / 100 << ", "
                 << round(result[k][i].y * 100) / 100 << ")\n";
    }

    initwindow(640, 480);
    setcolor(WHITE);
    rectangle(320 + wx1, 240 - wy2, 320 + wx2, 240 - wy1);
    drawPoly(poly, RED);
    outtextxy(10, 10, (char*)"Original polygon - press a key");
    getch();

    cleardevice();
    setcolor(WHITE);
    rectangle(320 + wx1, 240 - wy2, 320 + wx2, 240 - wy1);
    for (int k = 0; k < (int)result.size(); k++)
        drawPoly(result[k], YELLOW);
    outtextxy(10, 10, (char*)"Clipped polygon(s)");
    getch();

    closegraph();
    return 0;
}
