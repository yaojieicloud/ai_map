# TextDataReaderSettingsValidateColumnType Method

| TextDataReaderSettingsValidateColumnType Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Validates the data type string, and if valid return the 

            corresponding data type, otherwise returns Undefined.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)