# CustomShapeCollectionsTryLoadFromLibrary Method

| CustomShapeCollectionsTryLoadFromLibrary Method | Spotfire 15.1 API Reference |
| --- | --- |
Loads a shape collection from the library.Namespace:[Spotfire.Dxp.Application.Visuals.Shapes](N_Spotfire_Dxp_Application_Visuals_Shapes.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryLoadFromLibrary( LibraryItem libraryItem, out CustomShapeCollection customShapeCollection, out Exception exception )
```

##### Parameters
libraryItemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item to load.customShapeCollectionType:[Spotfire.Dxp.Application.Visuals.ShapesCustomShapeCollection](T_Spotfire_Dxp_Application_Visuals_Shapes_CustomShapeCollection.md)The shape collection that was loaded. Will be null on failure.exceptionType:SystemExceptionAny exception shown during the loading process.
##### Return Value
Type:BooleanTrue if the shape collection was successfully loaded, otherwise false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[CustomShapeCollections Class](T_Spotfire_Dxp_Application_Visuals_Shapes_CustomShapeCollections.md)[Spotfire.Dxp.Application.Visuals.Shapes Namespace](N_Spotfire_Dxp_Application_Visuals_Shapes.md)