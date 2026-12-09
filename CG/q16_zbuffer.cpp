// Q16: Z-buffer hidden surface removal (smaller z = nearer to viewer)
#include <graphics.h>
#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

struct Vertex {
    float x, y, z;
};

struct Face {
    vector<Vertex> v;
    int color;
};

float depthBuf[480][640];
int frameBuf[480][640];

// scan convert one polygon and do the depth test at every pixel
void fillFace(Face &f) {
    int n = f.v.size();
    for (int y = 0; y < 480; y++) {
        vector<float> xs, zs;
        for (int i = 0; i < n; i++) {
            Vertex a = f.v[i], b = f.v[(i + 1) % n];
            if ((a.y <= y && b.y > y) || (b.y <= y && a.y > y)) {
                float t = (y - a.y) / (b.y - a.y);
                xs.push_back(a.x + t * (b.x - a.x));
                zs.push_back(a.z + t * (b.z - a.z));   // z along the edge
            }
        }
        // sort intersections by x
        for (int i = 0; i < (int)xs.size(); i++)
            for (int j = i + 1; j < (int)xs.size(); j++)
                if (xs[j] < xs[i]) {
                    float t = xs[i]; xs[i] = xs[j]; xs[j] = t;
                    t = zs[i]; zs[i] = zs[j]; zs[j] = t;
                }

        for (int i = 0; i + 1 < (int)xs.size(); i += 2) {
            for (int x = ceil(xs[i]); x <= xs[i + 1]; x++) {
                if (x < 0 || x >= 640) continue;
                float z = zs[i];
                if (xs[i + 1] != xs[i])                // z across the line
                    z += (zs[i + 1] - zs[i]) * (x - xs[i]) / (xs[i + 1] - xs[i]);
                if (z < depthBuf[y][x]) {
                    depthBuf[y][x] = z;
                    frameBuf[y][x] = f.color;
                }
            }
        }
    }
}

void initBuffers() {
    for (int y = 0; y < 480; y++)
        for (int x = 0; x < 640; x++) {
            depthBuf[y][x] = 1e9;       // very far
            frameBuf[y][x] = BLACK;     // background
        }
}

void showFrame() {
    for (int y = 0; y < 480; y++)
        for (int x = 0; x < 640; x++)
            if (frameBuf[y][x] != BLACK)
                putpixel(x, y, frameBuf[y][x]);
}

int main() {
    int count;
    cout << "Number of polygons: ";
    cin >> count;
    cout << "Colors: 1=Blue 2=Green 3=Cyan 4=Red 5=Magenta 14=Yellow 15=White\n";

    vector<Face> faces(count);
    for (int p = 0; p < count; p++) {
        int n;
        cout << "\nPolygon " << p + 1 << " - number of vertices: ";
        cin >> n;
        cout << "Enter vertices (x y z):\n";
        for (int i = 0; i < n; i++) {
            Vertex v;
            cin >> v.x >> v.y >> v.z;
            v.x = 320 + v.x;             // convert to screen position
            v.y = 240 - v.y;
            faces[p].v.push_back(v);
        }
        cout << "Color number: ";
        cin >> faces[p].color;
    }

    initwindow(640, 480);

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. Draw WITHOUT Z-buffer (last polygon covers others)\n";
        cout << "2. Draw WITH Z-buffer (hidden surface removal)\n";
        cout << "3. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        if (choice == 1) {
            cleardevice();
            initBuffers();
            for (int p = 0; p < count; p++) {
                for (int y = 0; y < 480; y++)
                    for (int x = 0; x < 640; x++)
                        depthBuf[y][x] = 1e9;
                fillFace(faces[p]);
            }
            showFrame();
            outtextxy(10, 10, (char*)"Without Z-buffer");
        }
        else if (choice == 2) {
            cleardevice();
            initBuffers();
            for (int p = 0; p < count; p++)
                fillFace(faces[p]);
            showFrame();
            outtextxy(10, 10, (char*)"With Z-buffer (smaller z is in front)");
        }
        else if (choice != 3) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 3);

    closegraph();
    return 0;
}
