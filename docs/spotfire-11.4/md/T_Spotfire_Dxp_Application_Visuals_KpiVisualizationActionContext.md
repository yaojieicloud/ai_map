# KpiVisualizationActionContext Class

| KpiVisualizationActionContext Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Holds context information for an action invoked on a KPI visualization.
## Inheritance Hierarchy

---
SystemObjectPlotActionContextSpotfire.Dxp.Application.VisualsKpiVisualizationActionContextNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)