/*
   Licensed to the Apache Software Foundation (ASF) under one or more
   contributor license agreements.  See the NOTICE file distributed with
   this work for additional information regarding copyright ownership.
   The ASF licenses this file to You under the Apache License, Version 2.0
   (the "License"); you may not use this file except in compliance with
   the License.  You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
*/
$(document).ready(function() {

    $(".click-title").mouseenter( function(    e){
        e.preventDefault();
        this.style.cursor="pointer";
    });
    $(".click-title").mousedown( function(event){
        event.preventDefault();
    });

    // Ugly code while this script is shared among several pages
    try{
        refreshHitsPerSecond(true);
    } catch(e){}
    try{
        refreshResponseTimeOverTime(true);
    } catch(e){}
    try{
        refreshResponseTimePercentiles();
    } catch(e){}
});


var responseTimePercentilesInfos = {
        data: {"result": {"minY": 177.0, "minX": 0.0, "maxY": 663.0, "series": [{"data": [[0.0, 177.0], [0.1, 177.0], [0.2, 177.0], [0.3, 177.0], [0.4, 177.0], [0.5, 177.0], [0.6, 177.0], [0.7, 177.0], [0.8, 177.0], [0.9, 177.0], [1.0, 181.0], [1.1, 181.0], [1.2, 181.0], [1.3, 181.0], [1.4, 181.0], [1.5, 181.0], [1.6, 181.0], [1.7, 181.0], [1.8, 181.0], [1.9, 181.0], [2.0, 191.0], [2.1, 191.0], [2.2, 191.0], [2.3, 191.0], [2.4, 191.0], [2.5, 191.0], [2.6, 191.0], [2.7, 191.0], [2.8, 191.0], [2.9, 191.0], [3.0, 196.0], [3.1, 196.0], [3.2, 196.0], [3.3, 196.0], [3.4, 196.0], [3.5, 196.0], [3.6, 196.0], [3.7, 196.0], [3.8, 196.0], [3.9, 196.0], [4.0, 198.0], [4.1, 198.0], [4.2, 198.0], [4.3, 198.0], [4.4, 198.0], [4.5, 198.0], [4.6, 198.0], [4.7, 198.0], [4.8, 198.0], [4.9, 198.0], [5.0, 204.0], [5.1, 204.0], [5.2, 204.0], [5.3, 204.0], [5.4, 204.0], [5.5, 204.0], [5.6, 204.0], [5.7, 204.0], [5.8, 204.0], [5.9, 204.0], [6.0, 204.0], [6.1, 204.0], [6.2, 204.0], [6.3, 204.0], [6.4, 204.0], [6.5, 204.0], [6.6, 204.0], [6.7, 204.0], [6.8, 204.0], [6.9, 204.0], [7.0, 205.0], [7.1, 205.0], [7.2, 205.0], [7.3, 205.0], [7.4, 205.0], [7.5, 205.0], [7.6, 205.0], [7.7, 205.0], [7.8, 205.0], [7.9, 205.0], [8.0, 206.0], [8.1, 206.0], [8.2, 206.0], [8.3, 206.0], [8.4, 206.0], [8.5, 206.0], [8.6, 206.0], [8.7, 206.0], [8.8, 206.0], [8.9, 206.0], [9.0, 209.0], [9.1, 209.0], [9.2, 209.0], [9.3, 209.0], [9.4, 209.0], [9.5, 209.0], [9.6, 209.0], [9.7, 209.0], [9.8, 209.0], [9.9, 209.0], [10.0, 210.0], [10.1, 210.0], [10.2, 210.0], [10.3, 210.0], [10.4, 210.0], [10.5, 210.0], [10.6, 210.0], [10.7, 210.0], [10.8, 210.0], [10.9, 210.0], [11.0, 218.0], [11.1, 218.0], [11.2, 218.0], [11.3, 218.0], [11.4, 218.0], [11.5, 218.0], [11.6, 218.0], [11.7, 218.0], [11.8, 218.0], [11.9, 218.0], [12.0, 227.0], [12.1, 227.0], [12.2, 227.0], [12.3, 227.0], [12.4, 227.0], [12.5, 227.0], [12.6, 227.0], [12.7, 227.0], [12.8, 227.0], [12.9, 227.0], [13.0, 275.0], [13.1, 275.0], [13.2, 275.0], [13.3, 275.0], [13.4, 275.0], [13.5, 275.0], [13.6, 275.0], [13.7, 275.0], [13.8, 275.0], [13.9, 275.0], [14.0, 287.0], [14.1, 287.0], [14.2, 287.0], [14.3, 287.0], [14.4, 287.0], [14.5, 287.0], [14.6, 287.0], [14.7, 287.0], [14.8, 287.0], [14.9, 287.0], [15.0, 290.0], [15.1, 290.0], [15.2, 290.0], [15.3, 290.0], [15.4, 290.0], [15.5, 290.0], [15.6, 290.0], [15.7, 290.0], [15.8, 290.0], [15.9, 290.0], [16.0, 341.0], [16.1, 341.0], [16.2, 341.0], [16.3, 341.0], [16.4, 341.0], [16.5, 341.0], [16.6, 341.0], [16.7, 341.0], [16.8, 341.0], [16.9, 341.0], [17.0, 350.0], [17.1, 350.0], [17.2, 350.0], [17.3, 350.0], [17.4, 350.0], [17.5, 350.0], [17.6, 350.0], [17.7, 350.0], [17.8, 350.0], [17.9, 350.0], [18.0, 352.0], [18.1, 352.0], [18.2, 352.0], [18.3, 352.0], [18.4, 352.0], [18.5, 352.0], [18.6, 352.0], [18.7, 352.0], [18.8, 352.0], [18.9, 352.0], [19.0, 356.0], [19.1, 356.0], [19.2, 356.0], [19.3, 356.0], [19.4, 356.0], [19.5, 356.0], [19.6, 356.0], [19.7, 356.0], [19.8, 356.0], [19.9, 356.0], [20.0, 363.0], [20.1, 363.0], [20.2, 363.0], [20.3, 363.0], [20.4, 363.0], [20.5, 363.0], [20.6, 363.0], [20.7, 363.0], [20.8, 363.0], [20.9, 363.0], [21.0, 364.0], [21.1, 364.0], [21.2, 364.0], [21.3, 364.0], [21.4, 364.0], [21.5, 364.0], [21.6, 364.0], [21.7, 364.0], [21.8, 364.0], [21.9, 364.0], [22.0, 369.0], [22.1, 369.0], [22.2, 369.0], [22.3, 369.0], [22.4, 369.0], [22.5, 369.0], [22.6, 369.0], [22.7, 369.0], [22.8, 369.0], [22.9, 369.0], [23.0, 369.0], [23.1, 369.0], [23.2, 369.0], [23.3, 369.0], [23.4, 369.0], [23.5, 369.0], [23.6, 369.0], [23.7, 369.0], [23.8, 369.0], [23.9, 369.0], [24.0, 381.0], [24.1, 381.0], [24.2, 381.0], [24.3, 381.0], [24.4, 381.0], [24.5, 381.0], [24.6, 381.0], [24.7, 381.0], [24.8, 381.0], [24.9, 381.0], [25.0, 390.0], [25.1, 390.0], [25.2, 390.0], [25.3, 390.0], [25.4, 390.0], [25.5, 390.0], [25.6, 390.0], [25.7, 390.0], [25.8, 390.0], [25.9, 390.0], [26.0, 391.0], [26.1, 391.0], [26.2, 391.0], [26.3, 391.0], [26.4, 391.0], [26.5, 391.0], [26.6, 391.0], [26.7, 391.0], [26.8, 391.0], [26.9, 391.0], [27.0, 392.0], [27.1, 392.0], [27.2, 392.0], [27.3, 392.0], [27.4, 392.0], [27.5, 392.0], [27.6, 392.0], [27.7, 392.0], [27.8, 392.0], [27.9, 392.0], [28.0, 393.0], [28.1, 393.0], [28.2, 393.0], [28.3, 393.0], [28.4, 393.0], [28.5, 393.0], [28.6, 393.0], [28.7, 393.0], [28.8, 393.0], [28.9, 393.0], [29.0, 394.0], [29.1, 394.0], [29.2, 394.0], [29.3, 394.0], [29.4, 394.0], [29.5, 394.0], [29.6, 394.0], [29.7, 394.0], [29.8, 394.0], [29.9, 394.0], [30.0, 394.0], [30.1, 394.0], [30.2, 394.0], [30.3, 394.0], [30.4, 394.0], [30.5, 394.0], [30.6, 394.0], [30.7, 394.0], [30.8, 394.0], [30.9, 394.0], [31.0, 397.0], [31.1, 397.0], [31.2, 397.0], [31.3, 397.0], [31.4, 397.0], [31.5, 397.0], [31.6, 397.0], [31.7, 397.0], [31.8, 397.0], [31.9, 397.0], [32.0, 398.0], [32.1, 398.0], [32.2, 398.0], [32.3, 398.0], [32.4, 398.0], [32.5, 398.0], [32.6, 398.0], [32.7, 398.0], [32.8, 398.0], [32.9, 398.0], [33.0, 398.0], [33.1, 398.0], [33.2, 398.0], [33.3, 398.0], [33.4, 398.0], [33.5, 398.0], [33.6, 398.0], [33.7, 398.0], [33.8, 398.0], [33.9, 398.0], [34.0, 399.0], [34.1, 399.0], [34.2, 399.0], [34.3, 399.0], [34.4, 399.0], [34.5, 399.0], [34.6, 399.0], [34.7, 399.0], [34.8, 399.0], [34.9, 399.0], [35.0, 403.0], [35.1, 403.0], [35.2, 403.0], [35.3, 403.0], [35.4, 403.0], [35.5, 403.0], [35.6, 403.0], [35.7, 403.0], [35.8, 403.0], [35.9, 403.0], [36.0, 405.0], [36.1, 405.0], [36.2, 405.0], [36.3, 405.0], [36.4, 405.0], [36.5, 405.0], [36.6, 405.0], [36.7, 405.0], [36.8, 405.0], [36.9, 405.0], [37.0, 405.0], [37.1, 405.0], [37.2, 405.0], [37.3, 405.0], [37.4, 405.0], [37.5, 405.0], [37.6, 405.0], [37.7, 405.0], [37.8, 405.0], [37.9, 405.0], [38.0, 409.0], [38.1, 409.0], [38.2, 409.0], [38.3, 409.0], [38.4, 409.0], [38.5, 409.0], [38.6, 409.0], [38.7, 409.0], [38.8, 409.0], [38.9, 409.0], [39.0, 413.0], [39.1, 413.0], [39.2, 413.0], [39.3, 413.0], [39.4, 413.0], [39.5, 413.0], [39.6, 413.0], [39.7, 413.0], [39.8, 413.0], [39.9, 413.0], [40.0, 415.0], [40.1, 415.0], [40.2, 415.0], [40.3, 415.0], [40.4, 415.0], [40.5, 415.0], [40.6, 415.0], [40.7, 415.0], [40.8, 415.0], [40.9, 415.0], [41.0, 418.0], [41.1, 418.0], [41.2, 418.0], [41.3, 418.0], [41.4, 418.0], [41.5, 418.0], [41.6, 418.0], [41.7, 418.0], [41.8, 418.0], [41.9, 418.0], [42.0, 420.0], [42.1, 420.0], [42.2, 420.0], [42.3, 420.0], [42.4, 420.0], [42.5, 420.0], [42.6, 420.0], [42.7, 420.0], [42.8, 420.0], [42.9, 420.0], [43.0, 420.0], [43.1, 420.0], [43.2, 420.0], [43.3, 420.0], [43.4, 420.0], [43.5, 420.0], [43.6, 420.0], [43.7, 420.0], [43.8, 420.0], [43.9, 420.0], [44.0, 421.0], [44.1, 421.0], [44.2, 421.0], [44.3, 421.0], [44.4, 421.0], [44.5, 421.0], [44.6, 421.0], [44.7, 421.0], [44.8, 421.0], [44.9, 421.0], [45.0, 422.0], [45.1, 422.0], [45.2, 422.0], [45.3, 422.0], [45.4, 422.0], [45.5, 422.0], [45.6, 422.0], [45.7, 422.0], [45.8, 422.0], [45.9, 422.0], [46.0, 424.0], [46.1, 424.0], [46.2, 424.0], [46.3, 424.0], [46.4, 424.0], [46.5, 424.0], [46.6, 424.0], [46.7, 424.0], [46.8, 424.0], [46.9, 424.0], [47.0, 424.0], [47.1, 424.0], [47.2, 424.0], [47.3, 424.0], [47.4, 424.0], [47.5, 424.0], [47.6, 424.0], [47.7, 424.0], [47.8, 424.0], [47.9, 424.0], [48.0, 424.0], [48.1, 424.0], [48.2, 424.0], [48.3, 424.0], [48.4, 424.0], [48.5, 424.0], [48.6, 424.0], [48.7, 424.0], [48.8, 424.0], [48.9, 424.0], [49.0, 424.0], [49.1, 424.0], [49.2, 424.0], [49.3, 424.0], [49.4, 424.0], [49.5, 424.0], [49.6, 424.0], [49.7, 424.0], [49.8, 424.0], [49.9, 424.0], [50.0, 425.0], [50.1, 425.0], [50.2, 425.0], [50.3, 425.0], [50.4, 425.0], [50.5, 425.0], [50.6, 425.0], [50.7, 425.0], [50.8, 425.0], [50.9, 425.0], [51.0, 425.0], [51.1, 425.0], [51.2, 425.0], [51.3, 425.0], [51.4, 425.0], [51.5, 425.0], [51.6, 425.0], [51.7, 425.0], [51.8, 425.0], [51.9, 425.0], [52.0, 426.0], [52.1, 426.0], [52.2, 426.0], [52.3, 426.0], [52.4, 426.0], [52.5, 426.0], [52.6, 426.0], [52.7, 426.0], [52.8, 426.0], [52.9, 426.0], [53.0, 427.0], [53.1, 427.0], [53.2, 427.0], [53.3, 427.0], [53.4, 427.0], [53.5, 427.0], [53.6, 427.0], [53.7, 427.0], [53.8, 427.0], [53.9, 427.0], [54.0, 427.0], [54.1, 427.0], [54.2, 427.0], [54.3, 427.0], [54.4, 427.0], [54.5, 427.0], [54.6, 427.0], [54.7, 427.0], [54.8, 427.0], [54.9, 427.0], [55.0, 428.0], [55.1, 428.0], [55.2, 428.0], [55.3, 428.0], [55.4, 428.0], [55.5, 428.0], [55.6, 428.0], [55.7, 428.0], [55.8, 428.0], [55.9, 428.0], [56.0, 429.0], [56.1, 429.0], [56.2, 429.0], [56.3, 429.0], [56.4, 429.0], [56.5, 429.0], [56.6, 429.0], [56.7, 429.0], [56.8, 429.0], [56.9, 429.0], [57.0, 430.0], [57.1, 430.0], [57.2, 430.0], [57.3, 430.0], [57.4, 430.0], [57.5, 430.0], [57.6, 430.0], [57.7, 430.0], [57.8, 430.0], [57.9, 430.0], [58.0, 432.0], [58.1, 432.0], [58.2, 432.0], [58.3, 432.0], [58.4, 432.0], [58.5, 432.0], [58.6, 432.0], [58.7, 432.0], [58.8, 432.0], [58.9, 432.0], [59.0, 434.0], [59.1, 434.0], [59.2, 434.0], [59.3, 434.0], [59.4, 434.0], [59.5, 434.0], [59.6, 434.0], [59.7, 434.0], [59.8, 434.0], [59.9, 434.0], [60.0, 435.0], [60.1, 435.0], [60.2, 435.0], [60.3, 435.0], [60.4, 435.0], [60.5, 435.0], [60.6, 435.0], [60.7, 435.0], [60.8, 435.0], [60.9, 435.0], [61.0, 435.0], [61.1, 435.0], [61.2, 435.0], [61.3, 435.0], [61.4, 435.0], [61.5, 435.0], [61.6, 435.0], [61.7, 435.0], [61.8, 435.0], [61.9, 435.0], [62.0, 439.0], [62.1, 439.0], [62.2, 439.0], [62.3, 439.0], [62.4, 439.0], [62.5, 439.0], [62.6, 439.0], [62.7, 439.0], [62.8, 439.0], [62.9, 439.0], [63.0, 440.0], [63.1, 440.0], [63.2, 440.0], [63.3, 440.0], [63.4, 440.0], [63.5, 440.0], [63.6, 440.0], [63.7, 440.0], [63.8, 440.0], [63.9, 440.0], [64.0, 444.0], [64.1, 444.0], [64.2, 444.0], [64.3, 444.0], [64.4, 444.0], [64.5, 444.0], [64.6, 444.0], [64.7, 444.0], [64.8, 444.0], [64.9, 444.0], [65.0, 445.0], [65.1, 445.0], [65.2, 445.0], [65.3, 445.0], [65.4, 445.0], [65.5, 445.0], [65.6, 445.0], [65.7, 445.0], [65.8, 445.0], [65.9, 445.0], [66.0, 445.0], [66.1, 445.0], [66.2, 445.0], [66.3, 445.0], [66.4, 445.0], [66.5, 445.0], [66.6, 445.0], [66.7, 445.0], [66.8, 445.0], [66.9, 445.0], [67.0, 446.0], [67.1, 446.0], [67.2, 446.0], [67.3, 446.0], [67.4, 446.0], [67.5, 446.0], [67.6, 446.0], [67.7, 446.0], [67.8, 446.0], [67.9, 446.0], [68.0, 446.0], [68.1, 446.0], [68.2, 446.0], [68.3, 446.0], [68.4, 446.0], [68.5, 446.0], [68.6, 446.0], [68.7, 446.0], [68.8, 446.0], [68.9, 446.0], [69.0, 450.0], [69.1, 450.0], [69.2, 450.0], [69.3, 450.0], [69.4, 450.0], [69.5, 450.0], [69.6, 450.0], [69.7, 450.0], [69.8, 450.0], [69.9, 450.0], [70.0, 452.0], [70.1, 452.0], [70.2, 452.0], [70.3, 452.0], [70.4, 452.0], [70.5, 452.0], [70.6, 452.0], [70.7, 452.0], [70.8, 452.0], [70.9, 452.0], [71.0, 454.0], [71.1, 454.0], [71.2, 454.0], [71.3, 454.0], [71.4, 454.0], [71.5, 454.0], [71.6, 454.0], [71.7, 454.0], [71.8, 454.0], [71.9, 454.0], [72.0, 457.0], [72.1, 457.0], [72.2, 457.0], [72.3, 457.0], [72.4, 457.0], [72.5, 457.0], [72.6, 457.0], [72.7, 457.0], [72.8, 457.0], [72.9, 457.0], [73.0, 458.0], [73.1, 458.0], [73.2, 458.0], [73.3, 458.0], [73.4, 458.0], [73.5, 458.0], [73.6, 458.0], [73.7, 458.0], [73.8, 458.0], [73.9, 458.0], [74.0, 462.0], [74.1, 462.0], [74.2, 462.0], [74.3, 462.0], [74.4, 462.0], [74.5, 462.0], [74.6, 462.0], [74.7, 462.0], [74.8, 462.0], [74.9, 462.0], [75.0, 466.0], [75.1, 466.0], [75.2, 466.0], [75.3, 466.0], [75.4, 466.0], [75.5, 466.0], [75.6, 466.0], [75.7, 466.0], [75.8, 466.0], [75.9, 466.0], [76.0, 468.0], [76.1, 468.0], [76.2, 468.0], [76.3, 468.0], [76.4, 468.0], [76.5, 468.0], [76.6, 468.0], [76.7, 468.0], [76.8, 468.0], [76.9, 468.0], [77.0, 479.0], [77.1, 479.0], [77.2, 479.0], [77.3, 479.0], [77.4, 479.0], [77.5, 479.0], [77.6, 479.0], [77.7, 479.0], [77.8, 479.0], [77.9, 479.0], [78.0, 480.0], [78.1, 480.0], [78.2, 480.0], [78.3, 480.0], [78.4, 480.0], [78.5, 480.0], [78.6, 480.0], [78.7, 480.0], [78.8, 480.0], [78.9, 480.0], [79.0, 481.0], [79.1, 481.0], [79.2, 481.0], [79.3, 481.0], [79.4, 481.0], [79.5, 481.0], [79.6, 481.0], [79.7, 481.0], [79.8, 481.0], [79.9, 481.0], [80.0, 481.0], [80.1, 481.0], [80.2, 481.0], [80.3, 481.0], [80.4, 481.0], [80.5, 481.0], [80.6, 481.0], [80.7, 481.0], [80.8, 481.0], [80.9, 481.0], [81.0, 484.0], [81.1, 484.0], [81.2, 484.0], [81.3, 484.0], [81.4, 484.0], [81.5, 484.0], [81.6, 484.0], [81.7, 484.0], [81.8, 484.0], [81.9, 484.0], [82.0, 486.0], [82.1, 486.0], [82.2, 486.0], [82.3, 486.0], [82.4, 486.0], [82.5, 486.0], [82.6, 486.0], [82.7, 486.0], [82.8, 486.0], [82.9, 486.0], [83.0, 499.0], [83.1, 499.0], [83.2, 499.0], [83.3, 499.0], [83.4, 499.0], [83.5, 499.0], [83.6, 499.0], [83.7, 499.0], [83.8, 499.0], [83.9, 499.0], [84.0, 501.0], [84.1, 501.0], [84.2, 501.0], [84.3, 501.0], [84.4, 501.0], [84.5, 501.0], [84.6, 501.0], [84.7, 501.0], [84.8, 501.0], [84.9, 501.0], [85.0, 501.0], [85.1, 501.0], [85.2, 501.0], [85.3, 501.0], [85.4, 501.0], [85.5, 501.0], [85.6, 501.0], [85.7, 501.0], [85.8, 501.0], [85.9, 501.0], [86.0, 502.0], [86.1, 502.0], [86.2, 502.0], [86.3, 502.0], [86.4, 502.0], [86.5, 502.0], [86.6, 502.0], [86.7, 502.0], [86.8, 502.0], [86.9, 502.0], [87.0, 509.0], [87.1, 509.0], [87.2, 509.0], [87.3, 509.0], [87.4, 509.0], [87.5, 509.0], [87.6, 509.0], [87.7, 509.0], [87.8, 509.0], [87.9, 509.0], [88.0, 515.0], [88.1, 515.0], [88.2, 515.0], [88.3, 515.0], [88.4, 515.0], [88.5, 515.0], [88.6, 515.0], [88.7, 515.0], [88.8, 515.0], [88.9, 515.0], [89.0, 520.0], [89.1, 520.0], [89.2, 520.0], [89.3, 520.0], [89.4, 520.0], [89.5, 520.0], [89.6, 520.0], [89.7, 520.0], [89.8, 520.0], [89.9, 520.0], [90.0, 538.0], [90.1, 538.0], [90.2, 538.0], [90.3, 538.0], [90.4, 538.0], [90.5, 538.0], [90.6, 538.0], [90.7, 538.0], [90.8, 538.0], [90.9, 538.0], [91.0, 554.0], [91.1, 554.0], [91.2, 554.0], [91.3, 554.0], [91.4, 554.0], [91.5, 554.0], [91.6, 554.0], [91.7, 554.0], [91.8, 554.0], [91.9, 554.0], [92.0, 574.0], [92.1, 574.0], [92.2, 574.0], [92.3, 574.0], [92.4, 574.0], [92.5, 574.0], [92.6, 574.0], [92.7, 574.0], [92.8, 574.0], [92.9, 574.0], [93.0, 581.0], [93.1, 581.0], [93.2, 581.0], [93.3, 581.0], [93.4, 581.0], [93.5, 581.0], [93.6, 581.0], [93.7, 581.0], [93.8, 581.0], [93.9, 581.0], [94.0, 589.0], [94.1, 589.0], [94.2, 589.0], [94.3, 589.0], [94.4, 589.0], [94.5, 589.0], [94.6, 589.0], [94.7, 589.0], [94.8, 589.0], [94.9, 589.0], [95.0, 600.0], [95.1, 600.0], [95.2, 600.0], [95.3, 600.0], [95.4, 600.0], [95.5, 600.0], [95.6, 600.0], [95.7, 600.0], [95.8, 600.0], [95.9, 600.0], [96.0, 611.0], [96.1, 611.0], [96.2, 611.0], [96.3, 611.0], [96.4, 611.0], [96.5, 611.0], [96.6, 611.0], [96.7, 611.0], [96.8, 611.0], [96.9, 611.0], [97.0, 617.0], [97.1, 617.0], [97.2, 617.0], [97.3, 617.0], [97.4, 617.0], [97.5, 617.0], [97.6, 617.0], [97.7, 617.0], [97.8, 617.0], [97.9, 617.0], [98.0, 645.0], [98.1, 645.0], [98.2, 645.0], [98.3, 645.0], [98.4, 645.0], [98.5, 645.0], [98.6, 645.0], [98.7, 645.0], [98.8, 645.0], [98.9, 645.0], [99.0, 663.0], [99.1, 663.0], [99.2, 663.0], [99.3, 663.0], [99.4, 663.0], [99.5, 663.0], [99.6, 663.0], [99.7, 663.0], [99.8, 663.0], [99.9, 663.0]], "isOverall": false, "label": "GET /api/analytics", "isController": false}], "supportsControllersDiscrimination": true, "maxX": 100.0, "title": "Response Time Percentiles"}},
        getOptions: function() {
            return {
                series: {
                    points: { show: false }
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendResponseTimePercentiles'
                },
                xaxis: {
                    tickDecimals: 1,
                    axisLabel: "Percentiles",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Percentile value in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : %x.2 percentile was %y ms"
                },
                selection: { mode: "xy" },
            };
        },
        createGraph: function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesResponseTimePercentiles"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotResponseTimesPercentiles"), dataset, options);
            // setup overview
            $.plot($("#overviewResponseTimesPercentiles"), dataset, prepareOverviewOptions(options));
        }
};

/**
 * @param elementId Id of element where we display message
 */
function setEmptyGraph(elementId) {
    $(function() {
        $(elementId).text("No graph series with filter="+seriesFilter);
    });
}

// Response times percentiles
function refreshResponseTimePercentiles() {
    var infos = responseTimePercentilesInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyResponseTimePercentiles");
        return;
    }
    if (isGraph($("#flotResponseTimesPercentiles"))){
        infos.createGraph();
    } else {
        var choiceContainer = $("#choicesResponseTimePercentiles");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotResponseTimesPercentiles", "#overviewResponseTimesPercentiles");
        $('#bodyResponseTimePercentiles .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
}

var responseTimeDistributionInfos = {
        data: {"result": {"minY": 5.0, "minX": 100.0, "maxY": 49.0, "series": [{"data": [[300.0, 19.0], [600.0, 5.0], [100.0, 5.0], [200.0, 11.0], [400.0, 49.0], [500.0, 11.0]], "isOverall": false, "label": "GET /api/analytics", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 100, "maxX": 600.0, "title": "Response Time Distribution"}},
        getOptions: function() {
            var granularity = this.data.result.granularity;
            return {
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendResponseTimeDistribution'
                },
                xaxis:{
                    axisLabel: "Response times in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of responses",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                bars : {
                    show: true,
                    barWidth: this.data.result.granularity
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: function(label, xval, yval, flotItem){
                        return yval + " responses for " + label + " were between " + xval + " and " + (xval + granularity) + " ms";
                    }
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotResponseTimeDistribution"), prepareData(data.result.series, $("#choicesResponseTimeDistribution")), options);
        }

};

// Response time distribution
function refreshResponseTimeDistribution() {
    var infos = responseTimeDistributionInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyResponseTimeDistribution");
        return;
    }
    if (isGraph($("#flotResponseTimeDistribution"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesResponseTimeDistribution");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        $('#footerResponseTimeDistribution .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};


var syntheticResponseTimeDistributionInfos = {
        data: {"result": {"minY": 16.0, "minX": 0.0, "ticks": [[0, "Requests having \nresponse time <= 500ms"], [1, "Requests having \nresponse time > 500ms and <= 1,500ms"], [2, "Requests having \nresponse time > 1,500ms"], [3, "Requests in error"]], "maxY": 84.0, "series": [{"data": [[0.0, 84.0]], "color": "#9ACD32", "isOverall": false, "label": "Requests having \nresponse time <= 500ms", "isController": false}, {"data": [[1.0, 16.0]], "color": "yellow", "isOverall": false, "label": "Requests having \nresponse time > 500ms and <= 1,500ms", "isController": false}, {"data": [], "color": "orange", "isOverall": false, "label": "Requests having \nresponse time > 1,500ms", "isController": false}, {"data": [], "color": "#FF6347", "isOverall": false, "label": "Requests in error", "isController": false}], "supportsControllersDiscrimination": false, "maxX": 1.0, "title": "Synthetic Response Times Distribution"}},
        getOptions: function() {
            return {
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendSyntheticResponseTimeDistribution'
                },
                xaxis:{
                    axisLabel: "Response times ranges",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                    tickLength:0,
                    min:-0.5,
                    max:3.5
                },
                yaxis: {
                    axisLabel: "Number of responses",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                bars : {
                    show: true,
                    align: "center",
                    barWidth: 0.25,
                    fill:.75
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: function(label, xval, yval, flotItem){
                        return yval + " " + label;
                    }
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var options = this.getOptions();
            prepareOptions(options, data);
            options.xaxis.ticks = data.result.ticks;
            $.plot($("#flotSyntheticResponseTimeDistribution"), prepareData(data.result.series, $("#choicesSyntheticResponseTimeDistribution")), options);
        }

};

// Response time distribution
function refreshSyntheticResponseTimeDistribution() {
    var infos = syntheticResponseTimeDistributionInfos;
    prepareSeries(infos.data, true);
    if (isGraph($("#flotSyntheticResponseTimeDistribution"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesSyntheticResponseTimeDistribution");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        $('#footerSyntheticResponseTimeDistribution .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var activeThreadsOverTimeInfos = {
        data: {"result": {"minY": 8.799999999999997, "minX": 1.79727192E12, "maxY": 8.799999999999997, "series": [{"data": [[1.79727192E12, 8.799999999999997]], "isOverall": false, "label": "analytics users", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.79727192E12, "title": "Active Threads Over Time"}},
        getOptions: function() {
            return {
                series: {
                    stack: true,
                    lines: {
                        show: true,
                        fill: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of active threads",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: {
                    noColumns: 6,
                    show: true,
                    container: '#legendActiveThreadsOverTime'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                selection: {
                    mode: 'xy'
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : At %x there were %y active threads"
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesActiveThreadsOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotActiveThreadsOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewActiveThreadsOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Active Threads Over Time
function refreshActiveThreadsOverTime(fixTimestamps) {
    var infos = activeThreadsOverTimeInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if(isGraph($("#flotActiveThreadsOverTime"))) {
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesActiveThreadsOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotActiveThreadsOverTime", "#overviewActiveThreadsOverTime");
        $('#footerActiveThreadsOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var timeVsThreadsInfos = {
        data: {"result": {"minY": 177.0, "minX": 1.0, "maxY": 456.52112676056345, "series": [{"data": [[4.0, 204.0], [8.0, 412.3333333333333], [2.0, 177.0], [1.0, 204.0], [9.0, 397.25], [5.0, 206.0], [10.0, 456.52112676056345], [3.0, 198.33333333333334], [6.0, 316.1111111111111], [7.0, 388.3333333333333]], "isOverall": false, "label": "GET /api/analytics", "isController": false}, {"data": [[8.799999999999997, 412.51]], "isOverall": false, "label": "GET /api/analytics-Aggregated", "isController": false}], "supportsControllersDiscrimination": true, "maxX": 10.0, "title": "Time VS Threads"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    axisLabel: "Number of active threads",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Average response times in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: { noColumns: 2,show: true, container: '#legendTimeVsThreads' },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s: At %x.2 active threads, Average response time was %y.2 ms"
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesTimeVsThreads"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotTimesVsThreads"), dataset, options);
            // setup overview
            $.plot($("#overviewTimesVsThreads"), dataset, prepareOverviewOptions(options));
        }
};

// Time vs threads
function refreshTimeVsThreads(){
    var infos = timeVsThreadsInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyTimeVsThreads");
        return;
    }
    if(isGraph($("#flotTimesVsThreads"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesTimeVsThreads");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotTimesVsThreads", "#overviewTimesVsThreads");
        $('#footerTimeVsThreads .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var bytesThroughputOverTimeInfos = {
        data : {"result": {"minY": 220.0, "minX": 1.79727192E12, "maxY": 2388.3333333333335, "series": [{"data": [[1.79727192E12, 2388.3333333333335]], "isOverall": false, "label": "Bytes received per second", "isController": false}, {"data": [[1.79727192E12, 220.0]], "isOverall": false, "label": "Bytes sent per second", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.79727192E12, "title": "Bytes Throughput Over Time"}},
        getOptions : function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity) ,
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Bytes / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendBytesThroughputOverTime'
                },
                selection: {
                    mode: "xy"
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s at %x was %y"
                }
            };
        },
        createGraph : function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesBytesThroughputOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotBytesThroughputOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewBytesThroughputOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Bytes throughput Over Time
function refreshBytesThroughputOverTime(fixTimestamps) {
    var infos = bytesThroughputOverTimeInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if(isGraph($("#flotBytesThroughputOverTime"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesBytesThroughputOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotBytesThroughputOverTime", "#overviewBytesThroughputOverTime");
        $('#footerBytesThroughputOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
}

var responseTimesOverTimeInfos = {
        data: {"result": {"minY": 412.51, "minX": 1.79727192E12, "maxY": 412.51, "series": [{"data": [[1.79727192E12, 412.51]], "isOverall": false, "label": "GET /api/analytics", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.79727192E12, "title": "Response Time Over Time"}},
        getOptions: function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Average response time in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendResponseTimesOverTime'
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : at %x Average response time was %y ms"
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesResponseTimesOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotResponseTimesOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewResponseTimesOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Response Times Over Time
function refreshResponseTimeOverTime(fixTimestamps) {
    var infos = responseTimesOverTimeInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyResponseTimeOverTime");
        return;
    }
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if(isGraph($("#flotResponseTimesOverTime"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesResponseTimesOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotResponseTimesOverTime", "#overviewResponseTimesOverTime");
        $('#footerResponseTimesOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var latenciesOverTimeInfos = {
        data: {"result": {"minY": 412.4300000000001, "minX": 1.79727192E12, "maxY": 412.4300000000001, "series": [{"data": [[1.79727192E12, 412.4300000000001]], "isOverall": false, "label": "GET /api/analytics", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.79727192E12, "title": "Latencies Over Time"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Average response latencies in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendLatenciesOverTime'
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : at %x Average latency was %y ms"
                }
            };
        },
        createGraph: function () {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesLatenciesOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotLatenciesOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewLatenciesOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Latencies Over Time
function refreshLatenciesOverTime(fixTimestamps) {
    var infos = latenciesOverTimeInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyLatenciesOverTime");
        return;
    }
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if(isGraph($("#flotLatenciesOverTime"))) {
        infos.createGraph();
    }else {
        var choiceContainer = $("#choicesLatenciesOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotLatenciesOverTime", "#overviewLatenciesOverTime");
        $('#footerLatenciesOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var connectTimeOverTimeInfos = {
        data: {"result": {"minY": 0.23000000000000015, "minX": 1.79727192E12, "maxY": 0.23000000000000015, "series": [{"data": [[1.79727192E12, 0.23000000000000015]], "isOverall": false, "label": "GET /api/analytics", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.79727192E12, "title": "Connect Time Over Time"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getConnectTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Average Connect Time in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendConnectTimeOverTime'
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : at %x Average connect time was %y ms"
                }
            };
        },
        createGraph: function () {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesConnectTimeOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotConnectTimeOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewConnectTimeOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Connect Time Over Time
function refreshConnectTimeOverTime(fixTimestamps) {
    var infos = connectTimeOverTimeInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyConnectTimeOverTime");
        return;
    }
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if(isGraph($("#flotConnectTimeOverTime"))) {
        infos.createGraph();
    }else {
        var choiceContainer = $("#choicesConnectTimeOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotConnectTimeOverTime", "#overviewConnectTimeOverTime");
        $('#footerConnectTimeOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var responseTimePercentilesOverTimeInfos = {
        data: {"result": {"minY": 177.0, "minX": 1.79727192E12, "maxY": 663.0, "series": [{"data": [[1.79727192E12, 663.0]], "isOverall": false, "label": "Max", "isController": false}, {"data": [[1.79727192E12, 177.0]], "isOverall": false, "label": "Min", "isController": false}, {"data": [[1.79727192E12, 536.2]], "isOverall": false, "label": "90th percentile", "isController": false}, {"data": [[1.79727192E12, 662.8199999999999]], "isOverall": false, "label": "99th percentile", "isController": false}, {"data": [[1.79727192E12, 424.5]], "isOverall": false, "label": "Median", "isController": false}, {"data": [[1.79727192E12, 599.4499999999998]], "isOverall": false, "label": "95th percentile", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.79727192E12, "title": "Response Time Percentiles Over Time (successful requests only)"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true,
                        fill: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Response Time in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendResponseTimePercentilesOverTime'
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : at %x Response time was %y ms"
                }
            };
        },
        createGraph: function () {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesResponseTimePercentilesOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotResponseTimePercentilesOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewResponseTimePercentilesOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Response Time Percentiles Over Time
function refreshResponseTimePercentilesOverTime(fixTimestamps) {
    var infos = responseTimePercentilesOverTimeInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if(isGraph($("#flotResponseTimePercentilesOverTime"))) {
        infos.createGraph();
    }else {
        var choiceContainer = $("#choicesResponseTimePercentilesOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotResponseTimePercentilesOverTime", "#overviewResponseTimePercentilesOverTime");
        $('#footerResponseTimePercentilesOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};


var responseTimeVsRequestInfos = {
    data: {"result": {"minY": 194.5, "minX": 2.0, "maxY": 529.0, "series": [{"data": [[2.0, 194.5], [16.0, 288.5], [20.0, 529.0], [22.0, 401.0], [25.0, 430.0], [15.0, 405.0]], "isOverall": false, "label": "Successes", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 1000, "maxX": 25.0, "title": "Response Time Vs Request"}},
    getOptions: function() {
        return {
            series: {
                lines: {
                    show: false
                },
                points: {
                    show: true
                }
            },
            xaxis: {
                axisLabel: "Global number of requests per second",
                axisLabelUseCanvas: true,
                axisLabelFontSizePixels: 12,
                axisLabelFontFamily: 'Verdana, Arial',
                axisLabelPadding: 20,
            },
            yaxis: {
                axisLabel: "Median Response Time in ms",
                axisLabelUseCanvas: true,
                axisLabelFontSizePixels: 12,
                axisLabelFontFamily: 'Verdana, Arial',
                axisLabelPadding: 20,
            },
            legend: {
                noColumns: 2,
                show: true,
                container: '#legendResponseTimeVsRequest'
            },
            selection: {
                mode: 'xy'
            },
            grid: {
                hoverable: true // IMPORTANT! this is needed for tooltip to work
            },
            tooltip: true,
            tooltipOpts: {
                content: "%s : Median response time at %x req/s was %y ms"
            },
            colors: ["#9ACD32", "#FF6347"]
        };
    },
    createGraph: function () {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesResponseTimeVsRequest"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotResponseTimeVsRequest"), dataset, options);
        // setup overview
        $.plot($("#overviewResponseTimeVsRequest"), dataset, prepareOverviewOptions(options));

    }
};

// Response Time vs Request
function refreshResponseTimeVsRequest() {
    var infos = responseTimeVsRequestInfos;
    prepareSeries(infos.data);
    if (isGraph($("#flotResponseTimeVsRequest"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesResponseTimeVsRequest");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotResponseTimeVsRequest", "#overviewResponseTimeVsRequest");
        $('#footerResponseRimeVsRequest .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};


var latenciesVsRequestInfos = {
    data: {"result": {"minY": 192.5, "minX": 2.0, "maxY": 529.0, "series": [{"data": [[2.0, 192.5], [16.0, 288.5], [20.0, 529.0], [22.0, 401.0], [25.0, 430.0], [15.0, 405.0]], "isOverall": false, "label": "Successes", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 1000, "maxX": 25.0, "title": "Latencies Vs Request"}},
    getOptions: function() {
        return{
            series: {
                lines: {
                    show: false
                },
                points: {
                    show: true
                }
            },
            xaxis: {
                axisLabel: "Global number of requests per second",
                axisLabelUseCanvas: true,
                axisLabelFontSizePixels: 12,
                axisLabelFontFamily: 'Verdana, Arial',
                axisLabelPadding: 20,
            },
            yaxis: {
                axisLabel: "Median Latency in ms",
                axisLabelUseCanvas: true,
                axisLabelFontSizePixels: 12,
                axisLabelFontFamily: 'Verdana, Arial',
                axisLabelPadding: 20,
            },
            legend: { noColumns: 2,show: true, container: '#legendLatencyVsRequest' },
            selection: {
                mode: 'xy'
            },
            grid: {
                hoverable: true // IMPORTANT! this is needed for tooltip to work
            },
            tooltip: true,
            tooltipOpts: {
                content: "%s : Median Latency time at %x req/s was %y ms"
            },
            colors: ["#9ACD32", "#FF6347"]
        };
    },
    createGraph: function () {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesLatencyVsRequest"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotLatenciesVsRequest"), dataset, options);
        // setup overview
        $.plot($("#overviewLatenciesVsRequest"), dataset, prepareOverviewOptions(options));
    }
};

// Latencies vs Request
function refreshLatenciesVsRequest() {
        var infos = latenciesVsRequestInfos;
        prepareSeries(infos.data);
        if(isGraph($("#flotLatenciesVsRequest"))){
            infos.createGraph();
        }else{
            var choiceContainer = $("#choicesLatencyVsRequest");
            createLegend(choiceContainer, infos);
            infos.createGraph();
            setGraphZoomable("#flotLatenciesVsRequest", "#overviewLatenciesVsRequest");
            $('#footerLatenciesVsRequest .legendColorBox > div').each(function(i){
                $(this).clone().prependTo(choiceContainer.find("li").eq(i));
            });
        }
};

var hitsPerSecondInfos = {
        data: {"result": {"minY": 1.6666666666666667, "minX": 1.79727192E12, "maxY": 1.6666666666666667, "series": [{"data": [[1.79727192E12, 1.6666666666666667]], "isOverall": false, "label": "hitsPerSecond", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.79727192E12, "title": "Hits Per Second"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of hits / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: "#legendHitsPerSecond"
                },
                selection: {
                    mode : 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s at %x was %y.2 hits/sec"
                }
            };
        },
        createGraph: function createGraph() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesHitsPerSecond"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotHitsPerSecond"), dataset, options);
            // setup overview
            $.plot($("#overviewHitsPerSecond"), dataset, prepareOverviewOptions(options));
        }
};

// Hits per second
function refreshHitsPerSecond(fixTimestamps) {
    var infos = hitsPerSecondInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if (isGraph($("#flotHitsPerSecond"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesHitsPerSecond");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotHitsPerSecond", "#overviewHitsPerSecond");
        $('#footerHitsPerSecond .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
}

var codesPerSecondInfos = {
        data: {"result": {"minY": 1.6666666666666667, "minX": 1.79727192E12, "maxY": 1.6666666666666667, "series": [{"data": [[1.79727192E12, 1.6666666666666667]], "isOverall": false, "label": "200", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.79727192E12, "title": "Codes Per Second"}},
        getOptions: function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of responses / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: "#legendCodesPerSecond"
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "Number of Response Codes %s at %x was %y.2 responses / sec"
                }
            };
        },
    createGraph: function() {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesCodesPerSecond"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotCodesPerSecond"), dataset, options);
        // setup overview
        $.plot($("#overviewCodesPerSecond"), dataset, prepareOverviewOptions(options));
    }
};

// Codes per second
function refreshCodesPerSecond(fixTimestamps) {
    var infos = codesPerSecondInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if(isGraph($("#flotCodesPerSecond"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesCodesPerSecond");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotCodesPerSecond", "#overviewCodesPerSecond");
        $('#footerCodesPerSecond .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var transactionsPerSecondInfos = {
        data: {"result": {"minY": 1.6666666666666667, "minX": 1.79727192E12, "maxY": 1.6666666666666667, "series": [{"data": [[1.79727192E12, 1.6666666666666667]], "isOverall": false, "label": "GET /api/analytics-success", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.79727192E12, "title": "Transactions Per Second"}},
        getOptions: function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of transactions / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: "#legendTransactionsPerSecond"
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s at %x was %y transactions / sec"
                }
            };
        },
    createGraph: function () {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesTransactionsPerSecond"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotTransactionsPerSecond"), dataset, options);
        // setup overview
        $.plot($("#overviewTransactionsPerSecond"), dataset, prepareOverviewOptions(options));
    }
};

// Transactions per second
function refreshTransactionsPerSecond(fixTimestamps) {
    var infos = transactionsPerSecondInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyTransactionsPerSecond");
        return;
    }
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if(isGraph($("#flotTransactionsPerSecond"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesTransactionsPerSecond");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotTransactionsPerSecond", "#overviewTransactionsPerSecond");
        $('#footerTransactionsPerSecond .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var totalTPSInfos = {
        data: {"result": {"minY": 1.6666666666666667, "minX": 1.79727192E12, "maxY": 1.6666666666666667, "series": [{"data": [[1.79727192E12, 1.6666666666666667]], "isOverall": false, "label": "Transaction-success", "isController": false}, {"data": [], "isOverall": false, "label": "Transaction-failure", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.79727192E12, "title": "Total Transactions Per Second"}},
        getOptions: function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of transactions / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: "#legendTotalTPS"
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s at %x was %y transactions / sec"
                },
                colors: ["#9ACD32", "#FF6347"]
            };
        },
    createGraph: function () {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesTotalTPS"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotTotalTPS"), dataset, options);
        // setup overview
        $.plot($("#overviewTotalTPS"), dataset, prepareOverviewOptions(options));
    }
};

// Total Transactions per second
function refreshTotalTPS(fixTimestamps) {
    var infos = totalTPSInfos;
    // We want to ignore seriesFilter
    prepareSeries(infos.data, false, true);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 10800000);
    }
    if(isGraph($("#flotTotalTPS"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesTotalTPS");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotTotalTPS", "#overviewTotalTPS");
        $('#footerTotalTPS .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

// Collapse the graph matching the specified DOM element depending the collapsed
// status
function collapse(elem, collapsed){
    if(collapsed){
        $(elem).parent().find(".fa-chevron-up").removeClass("fa-chevron-up").addClass("fa-chevron-down");
    } else {
        $(elem).parent().find(".fa-chevron-down").removeClass("fa-chevron-down").addClass("fa-chevron-up");
        if (elem.id == "bodyBytesThroughputOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshBytesThroughputOverTime(true);
            }
            document.location.href="#bytesThroughputOverTime";
        } else if (elem.id == "bodyLatenciesOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshLatenciesOverTime(true);
            }
            document.location.href="#latenciesOverTime";
        } else if (elem.id == "bodyCustomGraph") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshCustomGraph(true);
            }
            document.location.href="#responseCustomGraph";
        } else if (elem.id == "bodyConnectTimeOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshConnectTimeOverTime(true);
            }
            document.location.href="#connectTimeOverTime";
        } else if (elem.id == "bodyResponseTimePercentilesOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshResponseTimePercentilesOverTime(true);
            }
            document.location.href="#responseTimePercentilesOverTime";
        } else if (elem.id == "bodyResponseTimeDistribution") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshResponseTimeDistribution();
            }
            document.location.href="#responseTimeDistribution" ;
        } else if (elem.id == "bodySyntheticResponseTimeDistribution") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshSyntheticResponseTimeDistribution();
            }
            document.location.href="#syntheticResponseTimeDistribution" ;
        } else if (elem.id == "bodyActiveThreadsOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshActiveThreadsOverTime(true);
            }
            document.location.href="#activeThreadsOverTime";
        } else if (elem.id == "bodyTimeVsThreads") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshTimeVsThreads();
            }
            document.location.href="#timeVsThreads" ;
        } else if (elem.id == "bodyCodesPerSecond") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshCodesPerSecond(true);
            }
            document.location.href="#codesPerSecond";
        } else if (elem.id == "bodyTransactionsPerSecond") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshTransactionsPerSecond(true);
            }
            document.location.href="#transactionsPerSecond";
        } else if (elem.id == "bodyTotalTPS") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshTotalTPS(true);
            }
            document.location.href="#totalTPS";
        } else if (elem.id == "bodyResponseTimeVsRequest") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshResponseTimeVsRequest();
            }
            document.location.href="#responseTimeVsRequest";
        } else if (elem.id == "bodyLatenciesVsRequest") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshLatenciesVsRequest();
            }
            document.location.href="#latencyVsRequest";
        }
    }
}

/*
 * Activates or deactivates all series of the specified graph (represented by id parameter)
 * depending on checked argument.
 */
function toggleAll(id, checked){
    var placeholder = document.getElementById(id);

    var cases = $(placeholder).find(':checkbox');
    cases.prop('checked', checked);
    $(cases).parent().children().children().toggleClass("legend-disabled", !checked);

    var choiceContainer;
    if ( id == "choicesBytesThroughputOverTime"){
        choiceContainer = $("#choicesBytesThroughputOverTime");
        refreshBytesThroughputOverTime(false);
    } else if(id == "choicesResponseTimesOverTime"){
        choiceContainer = $("#choicesResponseTimesOverTime");
        refreshResponseTimeOverTime(false);
    }else if(id == "choicesResponseCustomGraph"){
        choiceContainer = $("#choicesResponseCustomGraph");
        refreshCustomGraph(false);
    } else if ( id == "choicesLatenciesOverTime"){
        choiceContainer = $("#choicesLatenciesOverTime");
        refreshLatenciesOverTime(false);
    } else if ( id == "choicesConnectTimeOverTime"){
        choiceContainer = $("#choicesConnectTimeOverTime");
        refreshConnectTimeOverTime(false);
    } else if ( id == "choicesResponseTimePercentilesOverTime"){
        choiceContainer = $("#choicesResponseTimePercentilesOverTime");
        refreshResponseTimePercentilesOverTime(false);
    } else if ( id == "choicesResponseTimePercentiles"){
        choiceContainer = $("#choicesResponseTimePercentiles");
        refreshResponseTimePercentiles();
    } else if(id == "choicesActiveThreadsOverTime"){
        choiceContainer = $("#choicesActiveThreadsOverTime");
        refreshActiveThreadsOverTime(false);
    } else if ( id == "choicesTimeVsThreads"){
        choiceContainer = $("#choicesTimeVsThreads");
        refreshTimeVsThreads();
    } else if ( id == "choicesSyntheticResponseTimeDistribution"){
        choiceContainer = $("#choicesSyntheticResponseTimeDistribution");
        refreshSyntheticResponseTimeDistribution();
    } else if ( id == "choicesResponseTimeDistribution"){
        choiceContainer = $("#choicesResponseTimeDistribution");
        refreshResponseTimeDistribution();
    } else if ( id == "choicesHitsPerSecond"){
        choiceContainer = $("#choicesHitsPerSecond");
        refreshHitsPerSecond(false);
    } else if(id == "choicesCodesPerSecond"){
        choiceContainer = $("#choicesCodesPerSecond");
        refreshCodesPerSecond(false);
    } else if ( id == "choicesTransactionsPerSecond"){
        choiceContainer = $("#choicesTransactionsPerSecond");
        refreshTransactionsPerSecond(false);
    } else if ( id == "choicesTotalTPS"){
        choiceContainer = $("#choicesTotalTPS");
        refreshTotalTPS(false);
    } else if ( id == "choicesResponseTimeVsRequest"){
        choiceContainer = $("#choicesResponseTimeVsRequest");
        refreshResponseTimeVsRequest();
    } else if ( id == "choicesLatencyVsRequest"){
        choiceContainer = $("#choicesLatencyVsRequest");
        refreshLatenciesVsRequest();
    }
    var color = checked ? "black" : "#818181";
    if(choiceContainer != null) {
        choiceContainer.find("label").each(function(){
            this.style.color = color;
        });
    }
}

