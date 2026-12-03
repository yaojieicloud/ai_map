# TextDataReaderSettingsValidateColumnType Method

| TextDataReaderSettingsValidateColumnType Method | Spotfire 15.1 API Reference |
| --- | --- |
Validates the data type string, and if valid return the 

            corresponding data type, otherwise returns Undefined.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataType ValidateColumnType( string type )
```

##### Parameters
typeType:SystemStringA string representation of a data type.
##### Return Value
Type:[DataType](T_Spotfire_Dxp_Data_DataType.md)Returns the data type if the input string is valid, otherwize; Undefined.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)