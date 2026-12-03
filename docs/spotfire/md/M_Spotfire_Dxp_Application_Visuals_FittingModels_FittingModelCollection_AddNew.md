# FittingModelCollectionAddNew Method (TypeIdentifier)

| FittingModelCollectionAddNew Method (TypeIdentifier) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new fitting model. The type identifiers for the built-in fitting models are

            defined in[FittingModelTypeIdentifiers](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelTypeIdentifiers.md).Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public FittingModel AddNew( TypeIdentifier typeIdentifier )
```

##### Parameters
typeIdentifierType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifer of the fitting model.
##### Return Value
Type:[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)The newly created fitting model.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if no factory is found for the type identifier. |

## Examples

---
The following example shows how to add a StraightLineFittingModel from a TypeIdentifier.C#
```csharp
ScatterPlot plot = ...; FittingModel fittingModel = plot.FittingModels.AddNew(FittingModelTypeIdentifiers.StraightLineFittingModel);
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddNew Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)