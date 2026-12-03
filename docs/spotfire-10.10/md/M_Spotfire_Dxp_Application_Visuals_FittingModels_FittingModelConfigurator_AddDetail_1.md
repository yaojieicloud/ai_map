# FittingModelConfiguratorAddDetail Method (ReferencePoint, String, IDataFormatter)

| FittingModelConfiguratorAddDetail Method (ReferencePoint, String, IDataFormatter) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a[ReferenceDetailItem](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceDetailItem.md)to the specified point's details.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddDetail( ReferencePoint point, string resultVariableName, IDataFormatter defaultFormatter )
```

##### Parameters
pointType:[Spotfire.Dxp.Application.Visuals.FittingModelsReferencePoint](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferencePoint.md)The point.resultVariableNameType:SystemStringName of the result variable.defaultFormatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The default formatter. Can benull.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thepointisnull. |
| ArgumentNullException | Thrown if theresultVariableNameisnull. |
| ArgumentException | Thrown if theresultVariableNameis unknown to the[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)that this[FittingModelConfigurator](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)belongs to. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)AddDetail Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)