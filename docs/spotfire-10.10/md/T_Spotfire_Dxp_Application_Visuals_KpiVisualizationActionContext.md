# KpiVisualizationActionContext Class

| KpiVisualizationActionContext Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Holds context information for an action invoked on a KPI visualization.
## Inheritance Hierarchy

---
SystemObjectPlotActionContextSpotfire.Dxp.Application.VisualsKpiVisualizationActionContextNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)