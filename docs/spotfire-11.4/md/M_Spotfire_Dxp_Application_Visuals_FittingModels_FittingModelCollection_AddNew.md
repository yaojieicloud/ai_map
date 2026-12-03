# FittingModelCollectionAddNew Method (TypeIdentifier)

| FittingModelCollectionAddNew Method (TypeIdentifier) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new fitting model. The type identifiers for the built-in fitting models are

            defined in[FittingModelTypeIdentifiers](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelTypeIdentifiers.md).Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddNew Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)