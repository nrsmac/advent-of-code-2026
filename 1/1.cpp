#include <fstream>
#include <map>
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>

int main() {
    std::ifstream file("1_input.txt");
    if (!file) {
        std::cerr << "Could not open input.txt\n";
        return 1;
    }

    std::string line;
    std::map<std::string, int> counts;
    while (std::getline(file,line)){
        if (!line.empty()) {
            ++counts[line];
        }
    }

    std::array<std::pair<std::string, int>, 3> top;
    std::vector<std::pair<std::string, int>> entries;

    for (const auto& [key, count] : counts) {
        entries.push_back({key, count});
    }

    std::sort(entries.begin(), entries.end(), [](const auto& a, const auto& b) {
        return a.second > b.second;
    });

    long long prod = 1;
    for (std::size_t i = 0; i < entries.size() && i < 3; ++i) {
        const auto& [key, count] = entries[i];
        //std::cout << key << ' ' << count << '\n';
        prod *= std::stoll(entries[i].first);
    }
    std::cout << "most common: "<< prod << '\n';

    prod = 1;
    for (std::size_t i = 0; i < 3 && i < entries.size(); ++i) {
        const auto& [key, count] = entries[entries.size() -1 -i];
        //std::cout << key << ' ' << count << '\n';
        prod *= std::stoll(key);
    }
    std::cout << "least common: "<< prod << '\n';

}
