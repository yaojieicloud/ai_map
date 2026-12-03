# FittingModelConfiguratorAddDetail Method (ReferencePoint, String, IDataFormatter)

| FittingModelConfiguratorAddDetail Method (ReferencePoint, String, IDataFormatter) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a[ReferenceDetailItem](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceDetailItem.md)to the specified point's details.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)AddDetail Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)