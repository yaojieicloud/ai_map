# DataFunctionDefinitionLoad Method

| DataFunctionDefinitionLoad Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Create a function definition from the library.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static DataFunctionDefinition Load( LibraryItem functionLibraryItem, LibraryManager libraryManager )
```

##### Parameters
functionLibraryItemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item for the function definition to get.libraryManagerType:[Spotfire.Dxp.Framework.LibraryLibraryManager](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)The library manager.
##### Return Value
Type:[DataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md)The function definition.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | Thrown if it was not possible to open the file from the library. |
| ArgumentNullException | Thrown if any of the inputs are null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionDefinition Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)