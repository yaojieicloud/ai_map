# KpiVisualizationActionContext Class

| KpiVisualizationActionContext Class | Spotfire 15.1 API Reference |
| --- | --- |
Holds context information for an action invoked on a KPI visualization.
## Inheritance Hierarchy

---
SystemObjectPlotActionContextSpotfire.Dxp.Application.VisualsKpiVisualizationActionContextNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class KpiVisualizationActionContext : PlotActionContext
```

The KpiVisualizationActionContext type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ComparativeValue](P_Spotfire_Dxp_Application_Visuals_KpiVisualizationActionContext_ComparativeValue.md) | Gets the comparative value of the KPI visualization tile for which an action is invoked. May be null. |
|   | [HierarchyPathValues](P_Spotfire_Dxp_Application_Visuals_KpiVisualizationActionContext_HierarchyPathValues.md) | Gets the path of values identifying the leaf in a hierarchy for which an action is invoked. May be null or empty. |
|   | [Value](P_Spotfire_Dxp_Application_Visuals_KpiVisualizationActionContext_Value.md) | Gets the value of the KPI visualization tile for which an action is invoked. May be null. |
|   | [Visualization](P_Spotfire_Dxp_Application_Visuals_KpiVisualizationActionContext_Visualization.md) | Gets the KpiVisualization for which an action is invoked. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)