# TextDataReaderSettingsValidateColumnType Method

| TextDataReaderSettingsValidateColumnType Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Validates the data type string, and if valid return the 

            corresponding data type, otherwise returns Undefined.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)