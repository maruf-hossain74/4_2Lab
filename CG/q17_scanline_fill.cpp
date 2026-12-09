// Q17: Scan-line polygon filling with Edge Table and Active Edge Table
#include <graphics.h>
#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

struct Edge {
    int ymax;
    float x;       // x at the current scan line
    float invm;    // 1 / slope
};

vector<Edge> ET[480];   // index = y + 240

void printEdge(Edge e) {
    cout << "[ymax=" << e.ymax << " x=" << e.x << " 1/m=" << e.invm << "] ";
}

void sortByX(vector<Edge> &v) {
    for (int i = 0; i < (int)v.size(); i++)
        for (int j = i + 1; j < (int)v.size(); j++)
            if (v[j].x < v[i].x) {
                Edge t = v[i];
                v[i] = v[j];
                v[j] = t;
            }
}

int main() {
    int n;
    cout << "Number of vertices: ";
    cin >> n;
    vector<int> px(n), py(n);
    cout << "Enter vertices in order (x y), y between -240 and 239:\n";
    for (int i = 0; i < n; i++) {
        cin >> px[i] >> py[i];
        if (py[i] < -240 || py[i] > 239) {
            cout << "y is out of range\n";
            return 0;
        }
    }

    // build the Edge Table
    int low = 239, high = -240;
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;
        if (py[i] < low) low = py[i];
        if (py[i] > high) high = py[i];
        if (py[i] == py[j]) continue;        // skip horizontal edges

        int a = i, b = j;                    // a = lower end, b = upper end
        if (py[a] > py[b]) {
            a = j;
            b = i;
        }
        Edge e;
        e.ymax = py[b];
        e.x = px[a];
        e.invm = (float)(px[b] - px[a]) / (py[b] - py[a]);
        ET[py[a] + 240].push_back(e);
    }

    cout << "\n--- Edge Table ---\n";
    for (int y = low; y <= high; y++) {
        if (ET[y + 240].empty()) continue;
        sortByX(ET[y + 240]);
        cout << "y=" << y << ": ";
        for (int i = 0; i < (int)ET[y + 240].size(); i++)
            printEdge(ET[y + 240][i]);
        cout << endl;
    }

    initwindow(640, 480);

    cout << "\n--- Active Edge Table ---\n";
    vector<Edge> AET;
    for (int y = low; y < high; y++) {
        // 1. add edges starting at this scan line
        for (int i = 0; i < (int)ET[y + 240].size(); i++)
            AET.push_back(ET[y + 240][i]);

        // 2. remove edges that end here
        vector<Edge> keep;
        for (int i = 0; i < (int)AET.size(); i++)
            if (AET[i].ymax != y)
                keep.push_back(AET[i]);
        AET = keep;

        // 3. sort by x
        sortByX(AET);

        cout << "y=" << y << ": ";
        for (int i = 0; i < (int)AET.size(); i++)
            printEdge(AET[i]);
        cout << endl;

        // 4. fill between pairs
        for (int i = 0; i + 1 < (int)AET.size(); i += 2)
            for (int x = ceil(AET[i].x); x <= AET[i + 1].x; x++)
                putpixel(320 + x, 240 - y, YELLOW);
        delay(5);

        // 5. update x for the next scan line
        for (int i = 0; i < (int)AET.size(); i++)
            AET[i].x += AET[i].invm;
    }

    setcolor(WHITE);
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;
        line(320 + px[i], 240 - py[i], 320 + px[j], 240 - py[j]);
    }

    getch();
    closegraph();
    return 0;
}
