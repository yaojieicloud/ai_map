# ExternalDataType Enumeration

| ExternalDataType Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Specifies the data type of data source columns in the information model. Can be converted 
            to client side datatype with[FromExternalDataType(ExternalDataType)](M_Spotfire_Dxp_Data_DataType_FromExternalDataType.md)Namespace:[Spotfire.Dxp.Data.InformationModel](N_Spotfire_Dxp_Data_InformationModel.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(6, 0)] public enum ExternalDataType
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Undefined | 0 | The data type is unknown or unsupported. |
|   | Boolean | 1 | A bool column. |
|   | String | 2 | A string column. |
|   | Integer | 3 | A integer column. |
|   | LongInteger | 4 | A long integer column. |
|   | Real | 5 | A real column. |
|   | SingleReal | 6 | A single real column. |
|   | Currency | 7 | A currency column. |
|   | Date | 8 | A date column. |
|   | Time | 9 | A time column. |
|   | DateTime | 10 | A date time column. |
|   | Clob | 11 | A clob column, which in most ways is handled as a string column. |
|   | Blob | 12 | A blob column. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.InformationModel Namespace](N_Spotfire_Dxp_Data_InformationModel.md)