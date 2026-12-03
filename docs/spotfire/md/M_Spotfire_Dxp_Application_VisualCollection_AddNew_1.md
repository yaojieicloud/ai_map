# VisualCollectionAddNew Method (TypeIdentifier)

| VisualCollectionAddNew Method (TypeIdentifier) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a new[Visual](T_Spotfire_Dxp_Application_Visual.md)with a visual of the type identified byvisualTypeIdand adds it to the collection.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Visual AddNew( TypeIdentifier visualTypeId )
```

##### Parameters
visualTypeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The visual type identifier.
##### Return Value
Type:[Visual](T_Spotfire_Dxp_Application_Visual.md)The newly created[Visual](T_Spotfire_Dxp_Application_Visual.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If thevisualTypeIdisnull. |
| ArgumentException | If thevisualTypeIdis invalid. |

## Examples

---
The following example snippet shows how to add a bar chart to a visual collection.C#
```csharp
BarChart chart = page.Visuals.AddNew(VisualTypeIdentifiers.BarChart).As<BarChart>();
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualCollection Class](T_Spotfire_Dxp_Application_VisualCollection.md)AddNew Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)