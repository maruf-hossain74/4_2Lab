// Q18: Warnock area subdivision (smaller z = nearer to viewer)
#include <graphics.h>
#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

struct Face {
    vector<float> x, y;
    float A, B, C;      // plane: z = A*x + B*y + C
    int color;
};

enum { DISJOINT, CONTAINED, INTERSECTING, SURROUNDING };

vector<Face> faces;
vector<int> boxes;      // saved windows, to show the subdivision

float depthAt(Face &f, float x, float y) {
    return f.A * x + f.B * y + f.C;
}

bool pointInFace(Face &f, float px, float py) {
    bool inside = false;
    int n = f.x.size();
    for (int i = 0, j = n - 1; i < n; j = i++)
        if ((f.y[i] > py) != (f.y[j] > py) &&
            px < (f.x[j] - f.x[i]) * (py - f.y[i]) / (f.y[j] - f.y[i]) + f.x[i])
            inside = !inside;
    return inside;
}

// does the segment pass through the inside of the window?
bool edgeCrosses(float ax, float ay, float bx, float by,
                 float L, float T, float R, float Bt) {
    float dx = bx - ax, dy = by - ay;
    float p[4] = {-dx, dx, -dy, dy};
    float q[4] = {ax - L, R - ax, ay - T, Bt - ay};
    float u1 = 0, u2 = 1;
    for (int k = 0; k < 4; k++) {
        if (p[k] == 0) {
            if (q[k] <= 0) return false;
        } else {
            float r = q[k] / p[k];
            if (p[k] < 0 && r > u1) u1 = r;
            if (p[k] > 0 && r < u2) u2 = r;
        }
    }
    return u1 < u2;
}

int classify(Face &f, int L, int T, int w, int h) {
    int R = L + w, Bt = T + h;
    int n = f.x.size();

    bool allInside = true;
    for (int i = 0; i < n; i++)
        if (f.x[i] < L || f.x[i] > R || f.y[i] < T || f.y[i] > Bt)
            allInside = false;
    if (allInside) return CONTAINED;

    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;
        if (edgeCrosses(f.x[i], f.y[i], f.x[j], f.y[j], L, T, R, Bt))
            return INTERSECTING;
    }

    if (pointInFace(f, L + w / 2.0, T + h / 2.0)) return SURROUNDING;
    return DISJOINT;
}

void fillBox(int L, int T, int w, int h, int color) {
    for (int y = T; y < T + h; y++)
        for (int x = L; x < L + w; x++)
            putpixel(x, y, color);
}

void warnock(int L, int T, int w, int h, int level) {
    if (w <= 0 || h <= 0) return;

    if (w >= 4 && h >= 4) {
        boxes.push_back(L);
        boxes.push_back(T);
        boxes.push_back(w);
        boxes.push_back(h);
    }

    const char *names[4] = {"disjoint", "contained", "intersecting", "surrounding"};
    vector<int> list, type;          // polygons that are not disjoint
    for (int i = 0; i < (int)faces.size(); i++) {
        int t = classify(faces[i], L, T, w, h);
        if (level <= 1)              // print only the first two levels
            cout << "Level " << level << " window(" << L << "," << T << ","
                 << w << "x" << h << ") polygon " << i + 1 << ": "
                 << names[t] << endl;
        if (t != DISJOINT) {
            list.push_back(i);
            type.push_back(t);
        }
    }

    // case 1: nothing in this window
    if (list.empty()) {
        fillBox(L, T, w, h, BLACK);
        return;
    }

    // case 2: only one polygon
    if (list.size() == 1) {
        Face &f = faces[list[0]];
        if (type[0] == SURROUNDING) {
            fillBox(L, T, w, h, f.color);
        } else {
            for (int y = T; y < T + h; y++)
                for (int x = L; x < L + w; x++)
                    putpixel(x, y, pointInFace(f, x + 0.5, y + 0.5) ? f.color : BLACK);
        }
        return;
    }

    // case 3: a surrounding polygon is in front of all the others
    for (int i = 0; i < (int)list.size(); i++) {
        if (type[i] != SURROUNDING) continue;
        bool front = true;
        for (int j = 0; j < (int)list.size(); j++) {
            if (i == j) continue;
            for (int c = 0; c < 4; c++) {    // compare at the 4 corners
                int cx = L + (c % 2) * w;
                int cy = T + (c / 2) * h;
                if (depthAt(faces[list[i]], cx, cy) >= depthAt(faces[list[j]], cx, cy))
                    front = false;
            }
        }
        if (front) {
            fillBox(L, T, w, h, faces[list[i]].color);
            return;
        }
    }

    // case 4: window is a single pixel, choose the nearest polygon
    if (w == 1 && h == 1) {
        int color = BLACK;
        float best = 1e9;
        for (int i = 0; i < (int)list.size(); i++) {
            Face &f = faces[list[i]];
            if (pointInFace(f, L + 0.5, T + 0.5) && depthAt(f, L + 0.5, T + 0.5) < best) {
                best = depthAt(f, L + 0.5, T + 0.5);
                color = f.color;
            }
        }
        putpixel(L, T, color);
        return;
    }

    // otherwise divide into four quadrants
    int w1 = w / 2, h1 = h / 2;
    warnock(L, T, w1, h1, level + 1);
    warnock(L + w1, T, w - w1, h1, level + 1);
    warnock(L, T + h1, w1, h - h1, level + 1);
    warnock(L + w1, T + h1, w - w1, h - h1, level + 1);
}

int main() {
    int count;
    cout << "Number of polygons: ";
    cin >> count;
    cout << "Colors: 1=Blue 2=Green 3=Cyan 4=Red 5=Magenta 14=Yellow 15=White\n";

    for (int p = 0; p < count; p++) {
        Face f;
        int n;
        cout << "\nPolygon " << p + 1 << " - number of vertices: ";
        cin >> n;
        vector<float> z(n);
        cout << "Enter vertices of a flat polygon (x y z):\n";
        for (int i = 0; i < n; i++) {
            float x, y;
            cin >> x >> y >> z[i];
            f.x.push_back(320 + x);
            f.y.push_back(240 - y);
        }
        cout << "Color number: ";
        cin >> f.color;

        // find the plane z = Ax + By + C from three vertices
        bool found = false;
        for (int i = 2; i < n && !found; i++) {
            float ux = f.x[1] - f.x[0], uy = f.y[1] - f.y[0], uz = z[1] - z[0];
            float vx = f.x[i] - f.x[0], vy = f.y[i] - f.y[0], vz = z[i] - z[0];
            float d = ux * vy - uy * vx;
            if (fabs(d) > 0.001) {
                f.A = (uz * vy - uy * vz) / d;
                f.B = (ux * vz - uz * vx) / d;
                f.C = z[0] - f.A * f.x[0] - f.B * f.y[0];
                found = true;
            }
        }
        if (found)
            faces.push_back(f);
        else
            cout << "Polygon has no area, skipped\n";
    }

    initwindow(640, 480);

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. Show visible surfaces\n";
        cout << "2. Show screen subdivision (with surfaces)\n";
        cout << "3. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        if (choice == 1 || choice == 2) {
            cleardevice();
            boxes.clear();
            warnock(0, 0, 640, 480, 0);
            if (choice == 2) {
                setcolor(DARKGRAY);
                for (int i = 0; i < (int)boxes.size(); i += 4)
                    rectangle(boxes[i], boxes[i + 1],
                              boxes[i] + boxes[i + 2], boxes[i + 1] + boxes[i + 3]);
            }
            setcolor(WHITE);
            outtextxy(10, 10, (char*)(choice == 1 ? "Visible surfaces"
                                                  : "Subdivision of the screen"));
        }
        else if (choice != 3) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 3);

    closegraph();
    return 0;
}
