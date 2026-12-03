# DataTypeFromImportType Method

| DataTypeFromImportType Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Converts the type from an import source to the DataType used

            in the Data Manager.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static DataType FromImportType( Type type )
```

##### Parameters
typeType:SystemTypeThe import source .Net-type.
##### Return Value
Type:[DataType](T_Spotfire_Dxp_Data_DataType.md)The convertedDataType,DataType.Undefinedif no conversion was possible.
## Remarks

---
Note that this is not always possible to correctly determine the[DataType](T_Spotfire_Dxp_Data_DataType.md)from type since

            all the date and time types share the same representation type.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)