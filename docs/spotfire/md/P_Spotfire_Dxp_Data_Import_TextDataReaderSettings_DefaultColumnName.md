# TextDataReaderSettingsDefaultColumnName Property

| TextDataReaderSettingsDefaultColumnName Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the default column name. Add a "{0}" to get a 1-based index

            applied to the column name.

            If no "{0}" is added, one will be automatically appended to the end.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string DefaultColumnName { get; set; }
```

##### Property Value
Type:StringThe default column name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | This exception is thrown if the settings object is read only. |

## Remarks

---
This string may not include any strings like 

            "{<any characters>}", other than "{0}".
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)