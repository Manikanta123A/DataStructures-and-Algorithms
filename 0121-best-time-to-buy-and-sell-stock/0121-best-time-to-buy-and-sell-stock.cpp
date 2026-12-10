class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int maxpro = 0;
        int bought = prices[0];
        for (int val : prices){
            if ( val < bought){
                bought = val;
            }
            maxpro = max(maxpro , val-bought);
        }
        return maxpro;
    }
};