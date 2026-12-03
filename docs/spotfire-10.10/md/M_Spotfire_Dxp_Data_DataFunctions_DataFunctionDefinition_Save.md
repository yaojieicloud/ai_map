# DataFunctionDefinitionSave Method

| DataFunctionDefinitionSave Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Updates the function definition in the library.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public LibraryItem Save()
```

##### Return Value
Type:[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item for this function.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | Thrown if it was not possible to store the function definition in the library. |
| InvalidOperationException | If trying to use this function to save an unsaved functiondefinition. Use SaveAs instead. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionDefinition Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)