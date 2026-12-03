# CrossTablePlotExportText Method

| CrossTablePlotExportText Method | Spotfire 15.1 API Reference |
| --- | --- |
Exports the content of the cross table as tab separated text.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ExportText( TextWriter writer )
```

##### Parameters
writerType:System.IOTextWriterThe text writer.
## Remarks

---
Each cell value is formatted as displayed on screen, and the cells values are tab separated.

            Each row is terminated by a carriage return, line feed sequence (\r\n).
Cell text that contain quotes, tabs or newlines are escaped. An escaped text value is surrounded by quotes and each quote inside the text is duplicated. Any carriage return (\r) or carriage return, line feed sequence (\r\n) inside the text is replaced with a line feed (\n).

For example, 22" would become "22""" and Hello\r\nWorld. would become "Hello\nWorld."

## Examples

---
Saving the content of a cross table to a text file.
```csharp
using (StreamWriter writer = new StreamWriter("C:\\data.txt")) { crossTable.ExportText(writer); }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)