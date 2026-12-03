# FittingModelCollectionAddNew Method (TypeIdentifier)

| FittingModelCollectionAddNew Method (TypeIdentifier) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new fitting model. The type identifiers for the built-in fitting models are

            defined in[FittingModelTypeIdentifiers](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelTypeIdentifiers.md).Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddNew Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)