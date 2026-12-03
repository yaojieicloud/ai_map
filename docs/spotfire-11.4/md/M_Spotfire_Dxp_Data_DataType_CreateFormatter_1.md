# DataTypeCreateFormatter Method (CultureInfo)

| DataTypeCreateFormatter Method (CultureInfo) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Creates a culture specific formatter for this data type.
A formatter may configured by casting it to the corresponding formatter class. For numeric types (DataType.Integer, DataType.Long and DataType.Real) the formatter class is NumberFormatter. For date/time types (DataType.Date, DataType.Time and DataType.DateTime it is DateTimeFormatter. The formatter class for DataType.String is StringFormatter.
Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use CreateCultureSpecificFormatter(CultureInfo) instead.")] public IDataFormatter CreateFormatter( CultureInfo cultureInfo )
```

##### Parameters
cultureInfoType:System.GlobalizationCultureInfoThe culture information for this formatter.
##### Return Value
Type:[IDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)A formatter.
## Remarks

---
Formatters created with this method will always have a fixed culture. Use[CreateFormatter](M_Spotfire_Dxp_Data_DataType_CreateFormatter.md)instead, when the formatting should be 

            dynamically adapted to the culture of the current thread.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)CreateFormatter Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)