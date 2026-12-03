# FittingModelConfiguratorAddDetail Method (ReferenceCurve, String, IDataFormatter)

| FittingModelConfiguratorAddDetail Method (ReferenceCurve, String, IDataFormatter) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a[ReferenceDetailItem](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceDetailItem.md)to the specified curve's details.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AddDetail( ReferenceCurve curve, string resultVariableName, IDataFormatter defaultFormatter )
```

##### Parameters
curveType:[Spotfire.Dxp.Application.Visuals.FittingModelsReferenceCurve](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md)The curve.resultVariableNameType:SystemStringName of the result variable.defaultFormatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The default formatter. Can benull.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thecurveisnull. |
| ArgumentNullException | Thrown if theresultVariableNameisnull. |
| ArgumentException | Thrown if theresultVariableNameis unknown to the[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)that this[FittingModelConfigurator](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)belongs to. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)AddDetail Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)