# TableLayoutScrollPosition Property

| TableLayoutScrollPosition Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The current scroll position in the view. This point is expressed as an offset into the area of

            the non-frozen rows and columns. The valuePoint.Emptysignals that no scrolling has taken place.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableLayout Class](T_Spotfire_Dxp_Application_Visuals_TableLayout.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)