# ErrorBarsUpperExpression Property

| ErrorBarsUpperExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the expression used to define the 

            upper error of the error bar.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public string UpperExpression { get; set; }
```

##### Property Value
Type:String
## Remarks

---
The expression must evaluate to a numeric value.

            Pre-processor syntax is not supported.

            Expressions with pre-processor syntax will be stored as static values, that is, what it evaluates to when set.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ErrorBars Class](T_Spotfire_Dxp_Application_Visuals_ErrorBars.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)