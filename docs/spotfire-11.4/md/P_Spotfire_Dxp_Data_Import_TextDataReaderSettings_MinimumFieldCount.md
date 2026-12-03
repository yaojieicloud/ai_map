# TextDataReaderSettingsMinimumFieldCount Property

| TextDataReaderSettingsMinimumFieldCount Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the minimum number of columns in the data set.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)