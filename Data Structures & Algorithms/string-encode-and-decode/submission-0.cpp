class Solution {
public:
    // Encodes a list of strings to a single string.
    std::string encode(std::vector<std::string>& strs) {
        std::string encoded = "";
        for (const std::string& s : strs) {
            encoded += std::to_string(s.size()) + "#" + s;
        }
        return encoded;
    }

    // Decodes a single string to a list of strings.
    std::vector<std::string> decode(std::string s) {
        std::vector<std::string> result;
        int i = 0;
        int n = s.size();

        while (i < n) {
            int j = i;
            // Find the delimiter '#'
            while (s[j] != '#') {
                j++;
            }
            
            // Extract length and move index past '#'
            int length = std::stoi(s.substr(i, j - i));
            i = j + 1;

            // Extract the actual string using the known length
            result.push_back(s.substr(i, length));
            i += length;
        }

        return result;
    }
};