# DataSourcePromptMode Enumeration

| DataSourcePromptMode Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Defines how a[DataSource](T_Spotfire_Dxp_Data_DataSource.md)should prompt a user
            for settings when loading data.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum DataSourcePromptMode
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | None | 0 | Use current settings without prompting the user. |
|   | RequiredOnly | 1 | The user should be prompted for required information not included in the current settings. Optional settings should not be prompted. |
|   | All | 2 | The user should be prompted for input if applicable. The current settings should be used as default. |

## Remarks

---
Note that the application can run
            in a mode where it is not allowed to show a UI.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)