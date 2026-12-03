# DataTypeCreateCultureSpecificFormatter Method (CultureInfo)

| DataTypeCreateCultureSpecificFormatter Method (CultureInfo) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Creates a culture specific formatter for this data type.
A formatter may configured by casting it to the corresponding formatter class. For numeric types (DataType.Integer, DataType.Long and DataType.Real) the formatter class is NumberFormatter. For date/time types (DataType.Date, DataType.Time and DataType.DateTime it is DateTimeFormatter. The formatter class for DataType.String is StringFormatter.
Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use CreateCultureSpecificFormatter(string) instead.")] public IDataFormatter CreateCultureSpecificFormatter( CultureInfo cultureInfo )
```

##### Parameters
cultureInfoType:System.GlobalizationCultureInfoThe culture information for this formatter.
##### Return Value
Type:[IDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)A formatter.
## Remarks

---
Formatters created with this method will always have a fixed culture. Use[CreateLocalizedFormatter](M_Spotfire_Dxp_Data_DataType_CreateLocalizedFormatter.md)instead, when the formatting should be 

            dynamically adapted to the culture of the current thread.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)CreateCultureSpecificFormatter Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)