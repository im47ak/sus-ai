import React from 'react';

const AboutModal = ({ open, onClose }) => {
  if (!open) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-70">
      <div className="bg-[#170821] max-w-3xl w-full rounded-lg shadow-2xl p-8 border border-[#2d1b4e] relative" style={{maxHeight: '90vh', overflowY: 'auto'}}>
        <button
          className="absolute top-4 right-4 text-gray-400 hover:text-white text-2xl"
          onClick={onClose}
          aria-label="Close"
        >
          &times;
        </button>
        <h2 className="text-2xl font-bold mb-4 text-white">About Zerra - Platform Working</h2>
        <h3 className="text-lg font-semibold mt-6 mb-2 text-[#a78bfa]">System Architecture</h3>
        <div className="text-gray-200 text-sm mb-4">
          <b>Frontend:</b> Built with React.js, provides an interactive map, search, and coordinate input. Users select a location and choose between training a new model or using a pretrained model.<br/>
          <b>Backend:</b> FastAPI (Python) exposes REST endpoints. Handles requests by running four parallel analysis modules: Solar, Afforestation, Water Harvesting, and Windmill Feasibility.<br/>
          <b>Data Flow:</b> User input is sent to the backend, which fetches data from NASA Power API (solar, rainfall, wind), Google Earth Engine (satellite/NDVI), and uses ML (CatBoost) for solar prediction. Results are combined and returned, with AI-generated recommendations (Gemini AI).<br/>
          <b>External APIs:</b> NASA Power (climate), Google Earth Engine (satellite), Gemini AI (recommendations).
        </div>
        <pre className="bg-[#0f0617] text-gray-200 text-xs rounded p-3 overflow-x-auto mb-4 whitespace-pre-wrap">
{`
User (React) → [POST /sustainability-result] → FastAPI Backend
   ├─ Solar: NASA Power API, CatBoost ML (train/pretrained)
   ├─ Afforestation: Google Earth Engine, Sentinel-2 NDVI
   ├─ Water: NASA rainfall, soil, slope (GEE)
   ├─ Windmill: NASA wind, slope, NDVI
   └─ Gemini AI: Summarizes all results into actionable recommendations
`}
        </pre>
        <h3 className="text-lg font-semibold mt-6 mb-2 text-[#a78bfa]">Mathematical Formulas & Algorithms</h3>
        <div className="text-gray-200 text-sm mb-2">
          <b>1. Solar Potential (CatBoost Regression):</b><br/>
          <ul className="list-disc pl-5">
            <li>Features: Year, Month, DayOfYear, CLRSKY_SFC_SW_DWN, T2M, Day_Sin, Day_Cos, SWDWN_7d_avg, SWDWN_30d_avg, T2M_7d_avg</li>
            <li>Target: ALLSKY_SFC_SW_DWN (daily solar radiation)</li>
            <li>Model: CatBoostRegressor (iterations=1500, learning_rate=0.03, depth=8, loss=RMSE)</li>
            <li>Classification: <br/>
              &nbsp;&nbsp;• &gt;5.0: Excellent potential<br/>
              &nbsp;&nbsp;• 3.5-5.0: Good<br/>
              &nbsp;&nbsp;• 2.0-3.5: Moderate<br/>
              &nbsp;&nbsp;• &lt;2.0: Low
            </li>
          </ul>
          <b>2. Afforestation Feasibility (NDVI Analysis):</b><br/>
          <ul className="list-disc pl-5">
            <li>NDVI = (B8 - B4) / (B8 + B4), from Sentinel-2 bands</li>
            <li>Green Zone: NDVI &gt; 0.4, Barren Zone: NDVI &lt; 0.2</li>
            <li>Afforestation Potential: Overlap of barren and green buffer zones</li>
            <li>Feasibility: Green &gt; 20% and Potential &gt; 10% = Feasible</li>
          </ul>
          <b>3. Water Harvesting Score:</b><br/>
          <ul className="list-disc pl-5">
            <li>Rainfall Score: Normalized avg. annual rainfall (NASA)</li>
            <li>Soil Score: USDA soil class (OpenLandMap/GEE)</li>
            <li>Slope Score: 1.0 - (normalized slope from SRTM)</li>
            <li>Final Score: 0.5*Rainfall + 0.3*Soil + 0.2*(1-Slope)</li>
            <li>Feasibility: &ge;0.6 = Feasible, 0.4-0.6 = Moderate, &lt;0.4 = Not Feasible</li>
          </ul>
          <b>4. Windmill Feasibility:</b><br/>
          <ul className="list-disc pl-5">
            <li>Wind Score: Piecewise from NASA wind speed (0.0, 0.2, 0.5, 0.75, 1.0)</li>
            <li>Slope Score: max(1.0 - (slope_degrees / 15), 0.0)</li>
            <li>Land Score: Barren cover % (NDVI)</li>
            <li>Final Score: 0.5*Wind + 0.3*Slope + 0.2*Land</li>
            <li>Feasibility: &ge;0.6 = Feasible, 0.4-0.6 = Moderate, &lt;0.4 = Not Feasible</li>
          </ul>
        </div>
        <h3 className="text-lg font-semibold mt-6 mb-2 text-[#a78bfa]">Evaluation Metrics & Interpretation</h3>
        <div className="text-gray-200 text-sm mb-2">
          <b>Solar:</b> <br/>
          <ul className="list-disc pl-5">
            <li><b>RMSE (Root Mean Squared Error):</b> Measures prediction error of the CatBoost model. Lower is better. Calculated on a test set.</li>
            <li><b>Average Radiation:</b> Predicted mean daily kWh/m² for the year. Used for feasibility classification.</li>
            <li><b>Thresholds:</b> &gt;5.0 = Excellent, 3.5-5.0 = Good, 2.0-3.5 = Moderate, &lt;2.0 = Low.</li>
          </ul>
          <b>Afforestation:</b> <br/>
          <ul className="list-disc pl-5">
            <li><b>NDVI Accuracy:</b> If ground truth is available, compare NDVI-derived green/barren cover to actual land cover.</li>
            <li><b>Green/Barren/Potential %:</b> Percent of area classified as green, barren, or afforestation potential.</li>
            <li><b>Thresholds:</b> Green &gt; 20% and Potential &gt; 10% = Feasible.</li>
          </ul>
          <b>Water Harvesting:</b> <br/>
          <ul className="list-disc pl-5">
            <li><b>Composite Score (0-1):</b> Weighted sum of rainfall, soil, and slope. Higher is better.</li>
            <li><b>Thresholds:</b> &ge;0.6 = Feasible, 0.4-0.6 = Moderate, &lt;0.4 = Not Feasible.</li>
          </ul>
          <b>Windmill:</b> <br/>
          <ul className="list-disc pl-5">
            <li><b>Composite Score (0-1):</b> Weighted sum of wind, slope, and land. Higher is better.</li>
            <li><b>Thresholds:</b> &ge;0.6 = Feasible, 0.4-0.6 = Moderate, &lt;0.4 = Not Feasible.</li>
          </ul>
        </div>
        <h3 className="text-lg font-semibold mt-6 mb-2 text-[#a78bfa]">Model Training, Data Sources & Limitations</h3>
        <div className="text-gray-200 text-xs mb-2">
          <b>Model Training:</b> Solar model is trained on NASA Power data for a grid of Indian locations. "Train" mode fits a model for the selected location; "Pretrained" uses a model trained on many locations.<br/>
          <b>Data Sources:</b> NASA Power API (climate), Google Earth Engine (satellite), Sentinel-2 (NDVI), OpenLandMap (soil).<br/>
          <b>Limitations:</b> Satellite/cloud data may be missing for some locations/dates. Model accuracy depends on data quality and coverage. Feasibility thresholds are based on domain knowledge and may not reflect all local factors.<br/>
        </div>
        <div className="text-gray-400 text-xs mt-4">
          <b>For full details, see:</b> ARCHITECTURE_DIAGRAM.md and MATHEMATICAL_FORMULAS.md in the project root.
        </div>
        <div className="flex justify-center mt-8">
          <button
            className="px-6 py-2 bg-[#7c3aed] text-white rounded hover:bg-[#6d28d9] transition-colors text-base font-medium"
            onClick={onClose}
          >
            Back to Map
          </button>
        </div>
      </div>
    </div>
  );
};

export default AboutModal;
