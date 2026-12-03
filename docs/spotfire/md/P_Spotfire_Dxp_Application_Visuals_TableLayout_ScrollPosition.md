# TableLayoutScrollPosition Property

| TableLayoutScrollPosition Property | Spotfire 15.1 API Reference |
| --- | --- |
The current scroll position in the view. This point is expressed as an offset into the area of

            the non-frozen rows and columns. The valuePoint.Emptysignals that no scrolling has taken place.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public virtual Point ScrollPosition { get; }
```

##### Property Value
Type:Point
## Remarks

---
ThePointreturned from this property will sometimes lie outside of the area

            defined by the layout. This can occur due to filtering, etc. If so is the case, it should

            be interpreted that the scrolling position is at the end of the table.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableLayout Class](T_Spotfire_Dxp_Application_Visuals_TableLayout.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)