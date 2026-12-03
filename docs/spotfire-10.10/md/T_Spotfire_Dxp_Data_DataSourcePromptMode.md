# DataSourcePromptMode Enumeration

| DataSourcePromptMode Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Defines how a[DataSource](T_Spotfire_Dxp_Data_DataSource.md)should prompt a user
            for settings when loading data.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)