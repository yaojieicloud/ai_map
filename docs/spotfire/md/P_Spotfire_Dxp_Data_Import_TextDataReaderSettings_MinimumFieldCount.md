# TextDataReaderSettingsMinimumFieldCount Property

| TextDataReaderSettingsMinimumFieldCount Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the minimum number of columns in the data set.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int MinimumFieldCount { get; set; }
```

##### Property Value
Type:Int32The minimum number of columns in the data set.
## Remarks

---
If there are rows with less fields these will be ignored.

            Name and Type rows will not be ignored even if they have less fields.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)